# Demo script — the 2-session memory moment

The one thing that wins this: **showing memory persist across sessions.** Rehearse toward this.

## The walkthrough (≈ 90 seconds)
**Session 1**
1. Open ParikshaMind, enter your name (e.g. "vrund"), pick **Heat Transfer**.
2. Answer the quiz — deliberately **bomb it (e.g. 1/5)**. Finish.
3. Start again, pick **Fluid Mechanics**, and **ace it (5/5)** → marked **mastered**.
   (Behind the scenes: `remember()` stores each result; `improve()` re-weights the graph.)

**Refresh / reopen the app.** (Make this obvious on camera — it sells "persistent, not in-session state.")

**Session 2**
4. Enter the **same name**. The **"Welcome back" banner** appears:
   *"Welcome back — last time you scored 1/5 on Heat Transfer. Let's revisit that."* — straight from `recall()`.
5. Mastered topics (Fluid Mechanics) show **✓ mastered** and aren't re-tested — *never repeats what you know* (mastery + `forget()`).
6. (Optional flourish) Hit **Reset progress** to show `forget()` wiping the learner's memory live.

## Voiceover beats
- Problem: every AI tutor forgets you the moment the chat ends.
- Fix: Cognee gives it a real hybrid graph + vector memory.
- Name each API as it fires: welcome-back = `recall()`, re-weighting = `improve()`, mastered-dropped = `forget()`, every result = `remember()`.
- Impact close: millions of Indian government-exam aspirants, zero tools that remember their journey.

## Recording checklist
- [ ] `build_bank.py` has run → quizzes load instantly
- [ ] Uses real GSSSB JII topics (Heat Transfer, Fluid Mechanics, Circuit Protection, Semiconductors, Diodes, Safety & Protection)
- [ ] The app refresh/reopen between sessions is visible on camera
- [ ] Each Cognee API named as it fires
- [ ] Under ~2 min

## Notes
- All 6 topics work once `build_bank.py` has populated `question_bank.json`.
- Zero-budget stack: free Groq LLM + local fastembed. Quizzes served from the cached bank (instant); only the welcome-back `recall()` uses light runtime tokens.
