# Backend — FastAPI + Cognee

Python service that wraps the **validated** Cognee memory engine and exposes the quiz API to the frontend. (Self-hosted Cognee is a Python library, so this layer must be Python.)

## Day-1 setup (run on Jun 29 — NOT before)
```bash
cd backend
uv venv --python 3.12 && source .venv/bin/activate     # or: python3.12 -m venv .venv
uv pip install cognee fastembed "fastapi[standard]" uvicorn
cp ../.env.example .env                                 # then paste your free Gemini key into .env
```
The config in `.env.example` is **validated working** ($0): Gemini `gemini-2.5-flash` + local `fastembed` (BAAI/bge-small-en-v1.5, 384-dim). See `../CLAUDE.md` for the proven call pattern.

> ⚠️ Free Gemini ≈ ~10 req/min. cognify on a full syllabus makes many LLM calls — ingest in small batches and cache. Don't ingest the whole syllabus in one burst.

## Planned endpoints (build these — see `../PLAN.md`)
- `POST /session/start` → `recall()` mastery → pick topic → generate quiz (via Cognee `search`/GRAPH_COMPLETION)
- `POST /answer` → grade answer → `remember()` the result
- `POST /session/end` → `improve()` / memify → `forget()` mastered topics
- `GET /progress` → mastery graph for the UI (Cognee provenance/visualization)

## Run
```bash
uvicorn main:app --reload --port 8000
```
