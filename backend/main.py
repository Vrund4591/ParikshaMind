"""ParikshaMind backend — FastAPI over the Cognee memory layer.

Endpoints:
  GET  /health             liveness
  POST /session/start      recall() mastery -> generate quiz (search/GRAPH_COMPLETION)
  POST /answer             grade one answer (no LLM call)
  POST /session/end        remember() the result + improve() the learner's graph
  GET  /progress/{user}    recall() the learner's mastery summary

Session state is in-memory (single-process MVP). LLM calls happen only on
start (generate) and end (remember + improve) to respect free-Gemini rate limits.
"""

import uuid
from contextlib import suppress

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

import mastery
import memory
import question_bank

app = FastAPI(title="ParikshaMind API")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# In-memory session store: session_id -> {user_id, topic, questions, answers}
SESSIONS: dict[str, dict] = {}

DEFAULT_TOPIC = "Heat Transfer"


class StartReq(BaseModel):
    user_id: str = "demo"
    topic: str | None = None
    n: int = 5


class AnswerReq(BaseModel):
    session_id: str
    question_id: int
    choice: int


class EndReq(BaseModel):
    session_id: str


@app.get("/health")
async def health():
    return {"status": "ok"}


@app.post("/session/start")
async def session_start(req: StartReq):
    # recall() the learner's mastery to greet them + steer toward weak areas
    mastery_summary = await memory.recall_mastery(req.user_id)
    topic = req.topic or DEFAULT_TOPIC

    # Serve from the pre-generated bank (instant, zero LLM tokens). Only fall back
    # to live generation if the bank has nothing cached for this topic.
    questions = question_bank.get_questions(topic, req.n)
    if not questions:
        weak_hint = (
            f"Learner history: {mastery_summary} Emphasise their weak areas."
            if mastery_summary
            else ""
        )
        questions = await memory.generate_quiz(topic, n=req.n, weak_hint=weak_hint)
    if not questions:
        raise HTTPException(status_code=502, detail="Could not generate questions — please retry.")

    session_id = uuid.uuid4().hex
    SESSIONS[session_id] = {
        "user_id": req.user_id,
        "topic": topic,
        "questions": questions,
        "answers": {},
    }
    # Never send correct_index/explanation to the client up front
    client_questions = [
        {"id": i, "question": q["question"], "options": q["options"]}
        for i, q in enumerate(questions)
    ]
    return {
        "session_id": session_id,
        "topic": topic,
        "welcome_back": mastery_summary,  # "" for a brand-new learner
        "mastered": mastery.get_mastered(req.user_id),
        "questions": client_questions,
    }


@app.post("/answer")
async def answer(req: AnswerReq):
    sess = SESSIONS.get(req.session_id)
    if not sess:
        raise HTTPException(status_code=404, detail="Unknown session")
    if not (0 <= req.question_id < len(sess["questions"])):
        raise HTTPException(status_code=400, detail="Bad question id")
    q = sess["questions"][req.question_id]
    sess["answers"][req.question_id] = req.choice
    return {
        "correct": req.choice == q["correct_index"],
        "correct_index": q["correct_index"],
        "explanation": q["explanation"],
    }


@app.post("/session/end")
async def session_end(req: EndReq):
    sess = SESSIONS.get(req.session_id)
    if not sess:
        raise HTTPException(status_code=404, detail="Unknown session")
    qs, ans = sess["questions"], sess["answers"]
    total = len(qs)
    score = sum(1 for i, q in enumerate(qs) if ans.get(i) == q["correct_index"])
    mastered = total > 0 and score == total
    missed = [qs[i]["question"][:80] for i in range(total) if ans.get(i) != qs[i]["correct_index"]]

    # remember() the outcome into the learner's graph, then improve() (re-weight)
    await memory.remember_result(sess["user_id"], sess["topic"], score, total, missed)
    with suppress(Exception):
        await memory.improve_user(sess["user_id"])
    if mastered:
        mastery.mark_mastered(sess["user_id"], sess["topic"])  # retire from future sessions

    SESSIONS.pop(req.session_id, None)
    return {"topic": sess["topic"], "score": score, "total": total, "mastered": mastered}


@app.get("/progress/{user_id}")
async def progress(user_id: str):
    return {
        "summary": await memory.recall_mastery(user_id),
        "mastered": mastery.get_mastered(user_id),
    }


@app.post("/reset/{user_id}")
async def reset(user_id: str):
    """forget() the learner's entire graph memory + clear mastery (fresh start)."""
    with suppress(Exception):
        await memory.forget_user_memory(user_id)
    mastery.reset_user(user_id)
    return {"reset": True, "user_id": user_id}
