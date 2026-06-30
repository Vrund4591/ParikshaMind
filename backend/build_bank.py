"""One-time question-bank builder. Run when LLM tokens are available:

    .venv/bin/python build_bank.py

Generates a pool of grounded MCQs per topic (via Cognee search over the seeded
syllabus graph) and caches them to question_bank.json. After this, the app
serves quizzes instantly with zero runtime LLM cost.

Run only while the uvicorn server is STOPPED (one process can hold the graph lock).
"""
import asyncio

import memory
from question_bank import BANK_PATH, load_bank, save_bank

TOPICS = [
    "Fluid Mechanics",
    "Heat Transfer",
    "Safety & Protection",
    "Circuit Protection",
    "Semiconductors",
    "Diodes",
]
POOL_SIZE = 8  # questions generated per topic (sessions serve a random subset)


async def main():
    bank = load_bank()  # keep any already-built topics (resumable / token-frugal)
    for topic in TOPICS:
        if bank.get(topic):
            print(f">>> skip {topic} (already have {len(bank[topic])})")
            continue
        print(f">>> generating {POOL_SIZE} questions for {topic}")
        qs = await memory.generate_quiz(topic, n=POOL_SIZE)
        print(f"    got {len(qs)}")
        if qs:
            bank[topic] = qs
            save_bank(bank)  # save after each topic so a mid-run failure keeps progress
    total = sum(len(v) for v in bank.values())
    print(f">>> done. {total} questions across {len(bank)} topics -> {BANK_PATH.name}")


if __name__ == "__main__":
    asyncio.run(main())
