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
_Fill in during the build — point to the exact calls in `backend/`._

## Stack
React (Vite) · FastAPI · **Cognee (self-hosted)** · Gemini 2.5 Flash (free tier) · fastembed (local embeddings)

## Setup
_Fill in during the build. See `backend/README.md` and `frontend/README.md`._

## Demo
_Video link + screenshots go here._

## AI assistance disclosure
This project was built with the assistance of AI tools (Claude Code), as permitted by the hackathon rules. **(Required by the rules — keep this section.)**

## License
_TBD (MIT recommended)._
