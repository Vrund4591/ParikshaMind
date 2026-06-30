# ParikshaMind 🧠

> An AI exam-prep tutor for Indian government exams that actually **remembers your journey** — what you've mastered, where you're stuck, and what to tackle next — across every session. Powered by [Cognee](https://github.com/topoteretes/cognee) memory.

**Built for:** WeMakeDevs — *The Hangover Part AI* hackathon (Jun 29 – Jul 5, 2026) · Open-Source / self-hosted Cognee track.

---

## The problem
50M+ Indians grind government exams (UPSC / SSC / State PSC like GSSSB) with textbooks and YouTube. Every AI tutor forgets you the moment the chat ends — it re-asks what you've mastered, has no memory of your weak spots, and no sense of your progress.

## The solution
ParikshaMind uses Cognee's hybrid graph + vector memory so the tutor carries your context across infinite sessions:

| Cognee API | What it does here |
|------------|-------------------|
| `remember()` | store each session — topics covered, answers, mistakes |
| `recall()` | pull your mastery state before each session |
| `improve()` / memify | re-weight your weak areas over time |
| `forget()` | retire mastered topics so they're never re-tested |

**The demo moment:** Session 2 opens with *"Welcome back — last time you scored 2/5 on Emergency Provisions. Let's fix that first."* (and the topics you aced never reappear).

## How Cognee is used
A self-hosted Cognee knowledge graph (SQLite + LanceDB + Ladybug) is the memory layer. All four core APIs do visible work (`backend/memory.py`, `backend/main.py`):

- **`remember()`** — the GSSSB syllabus is ingested into a shared `syllabus` graph; every quiz result is remembered into a per-learner `user_<id>` graph.
- **`recall()`** — at each session start, recall the learner's mastery summary to greet them (*"Welcome back — last time you scored 2/5 on Heat Transfer…"*) and steer toward weak topics.
- **`search()` / GRAPH_COMPLETION** — questions are generated grounded in the syllabus graph (pre-generated into a question bank so runtime is instant).
- **`improve()`** — after each session, the learner's graph is re-weighted toward weak areas.
- **`forget()`** — mastered topics are retired so they're not re-tested.

## Stack
React (Vite) · FastAPI · **Cognee (self-hosted)** · **Groq `llama-3.3-70b` (free tier)** · fastembed (local embeddings). Zero paid services.

## Setup
**Backend** (Python + Cognee):
```bash
cd backend
uv venv --python 3.12 && uv pip install -r requirements.txt
cp ../.env.example .env          # add your free Groq key: https://console.groq.com/keys
.venv/bin/python ingest_syllabus.py   # one-time: seed the syllabus graph  (server stopped)
.venv/bin/python build_bank.py        # one-time: pre-generate the question bank (server stopped)
.venv/bin/uvicorn main:app --port 8000
```
**Frontend** (React + Vite):
```bash
cd frontend && npm install && npm run dev   # http://localhost:5173
```

## Demo
_Video link + screenshots go here._

## AI assistance disclosure
This project was built with the assistance of AI tools (Claude Code), as permitted by the hackathon rules. **(Required by the rules — keep this section.)**

## License
_TBD (MIT recommended)._
