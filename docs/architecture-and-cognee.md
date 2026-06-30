# Architecture & Cognee integration

## Components
- **Frontend** — React (Vite, TS). Quiz UI + "Welcome back" banner + mastery map. Talks to backend over HTTP.
- **Backend** — FastAPI (Python). Imports Cognee directly. Orchestrates the quiz loop and owns all memory calls.
- **Memory engine** — Cognee self-hosted (Python lib): SQLite (relational) + LanceDB (vector) + Ladybug (graph), all local/file-based.
- **LLM** — Gemini 2.5-flash (free) via litellm, configured in `.env`. Powers cognify (entity extraction) + GRAPH_COMPLETION generation.
- **Embeddings** — fastembed `BAAI/bge-small-en-v1.5` (local, 384-dim, free).

## Request flow (the quiz loop)
```
1. POST /session/start { user_id }
     backend: recall(user_id) -> mastery state, weak topics, last scores
     backend: choose target topic (weakest / not-yet-covered / due-for-review)
     backend: generate K MCQs grounded in syllabus for that topic
     -> { welcome_back_summary, topic, questions[] }

2. POST /answer { user_id, question_id, choice }
     backend: grade
     backend: remember("user <id> scored <0/1> on <topic>; concept <c>; <correct/wrong>")
     -> { correct, explanation, running_score }

3. POST /session/end { user_id }
     backend: improve()/memify  -> re-weight weak areas
     backend: forget() topics with mastery >= threshold over >= N sessions
     -> { summary, mastered[], next_focus }

4. GET /progress { user_id }
     backend: get_memory_provenance_graph / visualize  -> nodes+edges for the mastery map
```

## Cognee call shapes (confirm exact signatures on Day 1)
```python
import cognee
from cognee.modules.search.types import SearchType

# Ingest syllabus ONCE (batch to respect rate limits)
await cognee.add(topic_text, dataset_name="gsssb_syllabus")
await cognee.cognify(datasets=["gsssb_syllabus"])

# Recall mastery before a session (per-user dataset/node_set)
state = await cognee.search(
    query_text="Summarize this learner's mastery: weak topics, recent scores, what to revisit.",
    query_type=SearchType.GRAPH_COMPLETION,
    datasets=["user_<id>"],
)

# Generate quiz grounded in syllabus + the learner's weak areas
quiz = await cognee.search(
    query_text="Generate 5 MCQs on <topic> for someone weak here. Return question, 4 options, correct index, 1-line explanation.",
    query_type=SearchType.GRAPH_COMPLETION,
    datasets=["gsssb_syllabus"],
)

# Remember a result
await cognee.remember(f"User <id> scored 0/1 on '<topic>' — missed '<concept>'.", dataset_name="user_<id>")
# or the V1 equivalent: cognee.add(...) + cognee.cognify(...)

# After session
await cognee.improve()          # / cognee.memify(...)
await cognee.forget(...)        # retire mastered topics
```
Notes:
- `remember`/`recall`/`improve`/`forget` are the on-brand 1.0 surface (judges expect these). `add`/`cognify`/`search` are the validated V1 equivalents — use whichever signatures are cleaner on Day 1.
- GRAPH_COMPLETION returns LLM text — prompt it to emit JSON for MCQs and parse defensively (free Gemini may not always return perfect JSON; validate + one retry).

## Per-user isolation
Give each learner their own dataset (`user_<id>`) or `node_set`, separate from the shared `gsssb_syllabus` dataset. Recall/remember scoped to the user's dataset; quiz generation reads the syllabus dataset.

## Rate-limit strategy (free Gemini ~10 rpm)
- Ingest syllabus in small chunks with a short sleep between cognify calls.
- Cache generated questions per topic (don't regenerate every session).
- Backoff + retry on 429. Fallback model: `gemini-2.5-flash-lite`.
