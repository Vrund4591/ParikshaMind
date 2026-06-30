"""Cognee memory layer for ParikshaMind.

Thin wrapper around Cognee's four core APIs:
  remember()  -> ingest syllabus topics + learner results into the knowledge graph
  recall()    -> pull the learner's mastery state (weak/strong topics)
  search()    -> GRAPH_COMPLETION grounded in the syllabus, used to generate MCQs
  improve()   -> re-weight the learner's graph after a session
  forget()    -> retire mastered topics

Self-hosted Cognee (cognee 1.2.2) + free Gemini 2.5-flash + local fastembed.
Config is read from backend/.env at import time.
"""

import json
import re

import cognee
from cognee.modules.search.types import SearchType

SYLLABUS_DATASET = "syllabus"


def user_dataset(user_id: str) -> str:
    """Per-learner dataset keeps each user's memory isolated from the syllabus."""
    return f"user_{user_id}"


# --------------------------------------------------------------------------- #
# remember
# --------------------------------------------------------------------------- #
async def ingest_syllabus_topic(topic: str, content: str) -> None:
    """remember() one syllabus topic into the shared knowledge graph."""
    text = f"# {topic}\n\n{content}"
    await cognee.remember(text, dataset_name=SYLLABUS_DATASET, self_improvement=False)


async def remember_result(
    user_id: str, topic: str, score: int, total: int, missed: list[str] | None = None
) -> None:
    """remember() a learner's quiz result so mastery accrues in their own graph."""
    missed_txt = ("; struggled with: " + ", ".join(missed)) if missed else ""
    note = (
        f"Learner {user_id} scored {score} out of {total} on the topic "
        f"'{topic}'{missed_txt}."
    )
    await cognee.remember(note, dataset_name=user_dataset(user_id), self_improvement=False)


# --------------------------------------------------------------------------- #
# recall
# --------------------------------------------------------------------------- #
async def recall_mastery(user_id: str) -> str:
    """recall() a concise summary of the learner's weak vs mastered topics."""
    try:
        results = await cognee.recall(
            query_text=(
                "Summarize this learner's quiz performance so far: list which topics "
                "they are weak in (low scores) and which they have mastered (high "
                "scores). Be concise. If there is no history, say so."
            ),
            datasets=[user_dataset(user_id)],
            top_k=5,  # keep the recall prompt compact (free-tier token budget)
        )
    except Exception:
        return ""
    return _entries_text(results)


# --------------------------------------------------------------------------- #
# search -> MCQ generation (grounded in the syllabus graph)
# --------------------------------------------------------------------------- #
async def generate_quiz(topic: str, n: int = 5, weak_hint: str = "", attempts: int = 3) -> list[dict]:
    prompt = (
        f"Generate exactly {n} multiple-choice questions on '{topic}' for the GSSSB "
        f"Junior Industries Inspector exam, grounded in the syllabus knowledge. {weak_hint}\n"
        "Respond with ONLY a JSON array. Each element must be an object: "
        '{"question": "...", "options": ["...","...","...","..."], '
        '"correct_index": <0-3>, "explanation": "..."}. '
        "Exactly four options per question. No markdown, no text outside the JSON array."
    )
    # GRAPH_COMPLETION is free-form text; occasionally the LLM wraps or malforms the
    # JSON. Retry a few times so a one-off bad generation never breaks a session.
    for _ in range(attempts):
        results = await cognee.search(
            query_text=prompt,
            query_type=SearchType.GRAPH_COMPLETION,
            datasets=[SYLLABUS_DATASET],
            top_k=5,  # small retrieval context -> compact prompt, stays under Groq's 12K TPM
            wide_search_top_k=20,
        )
        mcqs = _parse_mcqs(_results_text(results))
        if mcqs:
            return mcqs
    return []


# --------------------------------------------------------------------------- #
# improve / forget
# --------------------------------------------------------------------------- #
async def improve_user(user_id: str) -> None:
    """improve() re-weights/enriches the learner's graph after a session."""
    await cognee.improve(dataset=user_dataset(user_id))


async def forget_user_memory(user_id: str) -> dict:
    """forget() the learner's memory (used to retire mastered topics)."""
    return await cognee.forget(dataset=user_dataset(user_id))


# --------------------------------------------------------------------------- #
# helpers
# --------------------------------------------------------------------------- #
def _results_text(results) -> str:
    if not results:
        return ""
    first = results[0]
    if isinstance(first, str):
        return first
    for attr in ("result", "answer", "text", "content"):
        v = getattr(first, attr, None)
        if isinstance(v, str):
            return v
    return str(first)


def _entries_text(results) -> str:
    if not results:
        return ""
    parts: list[str] = []
    for r in results:
        if isinstance(r, str):
            parts.append(r)
            continue
        for attr in ("result", "answer", "text", "content"):
            v = getattr(r, attr, None)
            if isinstance(v, str):
                parts.append(v)
                break
    return "\n".join(parts)


def _parse_mcqs(text: str) -> list[dict]:
    """Defensively parse a JSON array of MCQs from the LLM response."""
    if not text:
        return []
    cleaned = re.sub(
        r"^```(?:json)?\s*|\s*```$", "", text.strip(), flags=re.IGNORECASE | re.MULTILINE
    ).strip()
    match = re.search(r"\[.*\]", cleaned, re.DOTALL)
    if match:
        cleaned = match.group(0)
    try:
        data = json.loads(cleaned)
    except json.JSONDecodeError:
        return []
    out: list[dict] = []
    for q in data if isinstance(data, list) else []:
        if (
            isinstance(q, dict)
            and isinstance(q.get("question"), str)
            and isinstance(q.get("options"), list)
            and len(q["options"]) == 4
            and isinstance(q.get("correct_index"), int)
            and 0 <= q["correct_index"] <= 3
        ):
            out.append(
                {
                    "question": q["question"],
                    "options": [str(o) for o in q["options"]],
                    "correct_index": q["correct_index"],
                    "explanation": str(q.get("explanation", "")),
                }
            )
    return out
