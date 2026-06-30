# Frontend — React (Vite)

The quiz/chat UI. Polished but tight in scope — UX is a scored judging criterion.

## Day-1 setup (run on Jun 29 — NOT before)
```bash
cd frontend
npm create vite@latest . -- --template react-ts
npm install
npm run dev
```
Proxy API calls to the backend at `http://localhost:8000` (configure in `vite.config.ts`).

## Planned screens (see `../PLAN.md`)
- **Session screen** — the quiz loop: question → answer → instant feedback
- **"Welcome back" banner** — the memory moment: shows what `recall()` returned (last scores, what we're revisiting)
- **Mastery map** — visualize Cognee's knowledge graph lighting up as topics are mastered (use Cognee's provenance/visualization output)

Keep it to ~2 screens. The "Welcome back" moment is the demo centerpiece — make it shine.
