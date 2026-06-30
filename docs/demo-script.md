# Demo script — the 2-session memory moment

The single thing that wins this: **showing memory persist across sessions.** Build and rehearse toward this.

## The walkthrough (≈ 90 seconds)
**Session 1**
1. Open ParikshaMind. Topic: Indian Polity.
2. Get quizzed. Deliberately **bomb "Emergency Provisions" (e.g. 2/5)** and **ace "Fundamental Rights" (5/5)**.
3. End session. (Behind the scenes: `remember()` the results, `improve()` re-weights.)

**Close the app completely.** (Make this obvious on camera — it sells "persistent, not just in-session state.")

**Session 2**
4. Reopen. The **"Welcome back" banner** appears: *"Last time you scored 2/5 on Emergency Provisions. Let's revisit that before moving on."*
5. The session starts on Emergency Provisions — and **Fundamental Rights never comes up** (it was `forget()`-en as mastered).
6. (Optional flex) Show the **mastery map** — the knowledge graph with Emergency Provisions highlighted weak, Fundamental Rights mastered.

## What to say (voiceover beats)
- The problem: every AI tutor forgets you the moment the chat ends.
- The fix: Cognee gives it a real memory — a hybrid graph+vector knowledge store.
- Point at each moment: "this welcome-back came from `recall()`", "the re-weighting is `improve()`", "mastered topics dropped via `forget()`".
- Close on impact: 50M+ Indian aspirants, zero tools that remember their journey.

## Recording checklist
- [ ] Real GSSSB content loaded (authentic > generic)
- [ ] Clean screen, readable font size
- [ ] The app-close between sessions is visible
- [ ] Name each Cognee API as it fires
- [ ] Under ~2 min

## GSSSB content to prep (drop in ../syllabus/)
- A focused topic list (Polity, History, Geography, Current Affairs… pick 2–3 subjects).
- For each topic: a short paragraph of factual notes (this is what `cognee.add` ingests).
- Keep the demo subset small — enough to show mastery differences, not the entire syllabus (rate limits + cognify time).
