# PLAN.md — ParikshaMind 7-day build playbook

Hackathon build window: **Jun 29 – Jul 5, 2026** (solo). Goal: a polished, demo-ready adaptive quiz tutor whose memory is unmistakably Cognee. Protect scope — a working demo beats a half-built bigger thing.

> Before Day 1: drop GSSSB syllabus content into `docs/syllabus/` (topic list + short notes). That's the data we `remember()`.

---

## Day 1 (Jun 29) — Foundation + prove the memory round-trip
- [ ] `backend/`: venv + `uv pip install cognee fastembed "fastapi[standard]" uvicorn`; copy `.env.example` → `backend/.env`, add Gemini key.
- [ ] Re-confirm the proven pattern works here: `add → cognify → search` returns a grounded answer (it did on 2026-06-27).
- [ ] Confirm the on-brand API: `cognee.remember()` / `cognee.recall()` signatures (≈ add+cognify / search). Pick whichever you'll standardize on.
- [ ] Ingest the GSSSB syllabus into a dataset — **in small batches** (Gemini rate limit). Verify `recall`/`search` returns sensible topic info.
- [ ] `frontend/`: `npm create vite` (react-ts), hello-world calling a backend `/health`.
- **End of day:** syllabus is in Cognee's graph; frontend ↔ backend talk.

## Day 2 (Jun 30) — Quiz loop (backend)
- [ ] `POST /session/start`: pick a topic → generate N MCQs grounded in the syllabus (Cognee `search`/GRAPH_COMPLETION prompted to produce questions; parse into structured items).
- [ ] `POST /answer`: grade the answer; `remember()` the result ("scored X on topic Y, missed concept Z").
- [ ] Handle Gemini rate limits: small batches, simple retry/backoff, cache generated questions.
- **End of day:** a full quiz round works via API (curl/Postman).

## Day 3 (Jul 1) — Memory intelligence
- [ ] `POST /session/start` now calls `recall()` first → returns mastery state + the "Welcome back" summary + the next weak topic to drill.
- [ ] `POST /session/end`: run `improve()`/memify to re-weight weak areas.
- [ ] "What to study next" logic driven by recalled mastery.
- **End of day:** the system resumes intelligently across sessions (the core differentiator).

## Day 4 (Jul 2) — Frontend (the demo UI)
- [ ] Quiz screen: question → answer → instant feedback, clean and fast.
- [ ] **"Welcome back" banner** — surfaces what `recall()` returned (last scores, what we're revisiting). This is the demo centerpiece — make it shine.
- [ ] Wire fully to the backend.
- **End of day:** clickable end-to-end demo.

## Day 5 (Jul 3) — forget() + the mastery map (UX flex)
- [ ] `forget()` topics scored consistently high → they stop appearing.
- [ ] Mastery map: visualize Cognee's knowledge graph lighting up as topics are mastered (use `visualize_memory_provenance` / `get_memory_provenance_graph`).
- [ ] Polish: loading states, empty states, error handling for rate limits.
- **End of day:** all 4 Cognee APIs visibly in use; UI feels real.

## Day 6 (Jul 4) — Demo + docs (the points multiplier)
- [ ] Seed real GSSSB content; rehearse + **record the 2-session demo** (see `docs/demo-script.md`).
- [ ] Fill `README.md`: problem, solution, **How Cognee is used** (point to exact calls), setup, screenshots.
- [ ] Draft the **blog post** (side-track Keychron prize) — your build journey + how Cognee gives memory.
- **End of day:** demo video + README done.

## Day 7 (Jul 5) — Buffer, polish, submit
- [ ] Buffer for slippage; final polish.
- [ ] Final demo video; submission write-up.
- [ ] **Declare AI-assistant use in the WeMakeDevs submission** (required).
- [ ] Social post (tag @wemakedevs + Cognee — side-track swag). Submit before 11:59 PM.

---

## Judging criteria (build toward all six)
Impact · Creativity · Technical Excellence · **Best Use of Cognee** · UX · Presentation. The demo + README carry presentation; the cross-session memory carries impact + Cognee depth.

## Risk register
- **Gemini free-tier rate limits (~10 req/min):** biggest risk. Batch ingestion, cache questions, backoff. Fallback model: `gemini-2.5-flash-lite` (higher headroom) or `gemini-flash-latest`.
- **cognify latency/cost on a big syllabus:** ingest a focused subset for the demo, not the entire syllabus.
- **Scope creep:** if behind, cut the mastery-map viz before cutting the memory loop. The memory loop is the project.
- **8GB RAM:** keep to one backend + vite + browser; close other apps during cognify.

## Submission checklist
- [ ] Working demo (video) · [ ] README with Cognee usage · [ ] All 4 APIs used · [ ] AI disclosure · [ ] Blog post · [ ] Social post · [ ] Submitted before deadline
