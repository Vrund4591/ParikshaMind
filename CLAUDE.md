# CLAUDE.md — ParikshaMind

Operating manual for this project. Read this first, then `PLAN.md` for the day-by-day build.

## What this is
**ParikshaMind** — an AI exam-prep tutor for Indian government exams (UPSC/SSC/State PSC) whose edge is **persistent Cognee memory**. It remembers what the learner covered, where they're weak, and never re-teaches mastered topics — across infinite sessions.

**Core loop:** adaptive quiz tutor. **Demo moment:** Session 2 opens with *"Welcome back — last time you scored 2/5 on Emergency Provisions, let's fix that first"* (mastered topics never reappear). **Build generic, demo with the real GSSSB syllabus** (`docs/syllabus/`).

## ⚠️ Status & rules
- **Build window: Jun 29 – Jul 5, 2026.** Hackathon rule: coding starts Jun 29. If today is on/after Jun 29 → **build per `PLAN.md`**. Before that → planning/notes only.
- **Engine is already VALIDATED** (2026-06-27): the full Cognee pipeline runs on this machine, $0. Day 1 is building, not config debugging.
- **Must use Cognee for memory** (it's the whole point — and "Best Use of Cognee" is a top judging criterion).
- **AI-assistant use MUST be declared in the WeMakeDevs submission** — non-disclosure = disqualification. Keep the disclosure section in `README.md`.
- IP belongs to the builder. Solo project.

## Locked decisions
- **Track:** self-hosted / Open Source (MacBook prize). Cognee Cloud was waitlisted; self-hosted has no dependency risk. (Same REST surface, so a Cloud swap later is trivial if it opens.)
- **Stack:** **React (Vite)** frontend + **FastAPI (Python)** backend that imports Cognee directly + **Cognee self-hosted** + **free Gemini 2.5-flash** + **local fastembed**. Backend is Python because self-hosted Cognee is a Python-only library.
- **Scope:** generic engine, GSSSB syllabus for the demo. ~2 frontend screens. Solo, 7 days — protect scope.

## Architecture
```
React (Vite)  ──HTTP──►  FastAPI backend  ──imports──►  Cognee (Python lib)  ──►  Gemini 2.5-flash (LLM)
  quiz UI                /session/start                  remember/recall/                 + fastembed (local embeddings)
  "Welcome back"         /answer                          improve/forget                  SQLite + LanceDB + Ladybug (local, file-based)
  mastery map            /session/end, /progress
```
Two dev processes: `uvicorn` (:8000) + `vite` (:5173). Fine on 8GB RAM — heavy LLM work is offloaded to Gemini's API, not local.

## The VALIDATED Cognee setup (proven working — do not re-litigate)
Config lives in `.env.example` → copy to `backend/.env` + add the free Gemini key.
- LLM: `LLM_PROVIDER=gemini`, `LLM_MODEL=gemini/gemini-2.5-flash`
  - ⚠️ `gemini-2.0-flash` / `-lite` return free-tier **`limit: 0`** — do NOT use them. `2.5-flash` works.
- Embeddings: `EMBEDDING_PROVIDER=fastembed`, `EMBEDDING_MODEL=BAAI/bge-small-en-v1.5`, `EMBEDDING_DIMENSIONS=384` (local, free).
- `ENABLE_BACKEND_ACCESS_CONTROL=false` (single-user local mode).
- ⚠️ **Free Gemini ≈ 10 req/min.** cognify makes many LLM calls — ingest the syllabus in small batches + cache; never burst the whole thing.

Proven pattern (this exact flow returned a correct grounded answer):
```python
import cognee
from cognee.modules.search.types import SearchType
await cognee.add(text)                 # ingest
await cognee.cognify()                 # build knowledge graph (Gemini extracts entities)
ans = await cognee.search(query_text="...", query_type=SearchType.GRAPH_COMPLETION)
```
All 4 hackathon-branded APIs are also exposed: `cognee.remember / recall / improve / memify / forget` — prefer these for the on-brand "Best Use of Cognee" story (confirm their exact signatures on Day 1; `remember` ≈ add+cognify, `recall` ≈ search). Also available: `cognee.visualize_memory_provenance` / `get_memory_provenance_graph` — use for the **mastery-map** UI.

## 4 Cognee APIs → features
| API | Feature |
|-----|---------|
| `remember` | store the syllabus once; store each session's Q&A + mistakes |
| `recall` | before a session, pull mastery/weak areas → decide topic + the "Welcome back" summary |
| `improve` / memify | after a session, re-weight weak topics in the graph |
| `forget` | retire topics scored consistently high → never re-tested |

## Data model (memory)
- **Syllabus** ingested once → topic/subtopic/concept knowledge graph.
- **Per learner:** isolate with a Cognee `dataset` (or `node_set`) per user. For the demo, one user.
- **Session results:** each answer → a memory ("scored X on topic Y; missed concept Z"), linked to the topic node. Mastery emerges from recalling these.

## Conventions
- Python: ruff format, type hints, async. Frontend: React + TypeScript (Vite).
- Conventional commits (`feat:`, `fix:`). Keep the AI-disclosure section in README.
- Secrets only in `backend/.env` (gitignored) — never hardcode the key.

## Start here
1. `PLAN.md` — the day-by-day build playbook + submission checklist.
2. `docs/architecture-and-cognee.md` — deeper design + exact Cognee call shapes.
3. `docs/demo-script.md` — the winning 2-session demo walkthrough.
4. `docs/syllabus/` — drop GSSSB syllabus content here (the data we `remember`).
