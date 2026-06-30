"""Seed the demo syllabus subset into Cognee's `syllabus` dataset.

Run from backend/:  .venv/bin/python ingest_syllabus.py

Prunes existing data first (clean demo state), then ingests a focused subset of
topic sections pulled straight from docs/syllabus/. Throttled via the
LLM_RATE_LIMIT_* settings in .env, so it is slow but won't hit free-Gemini limits.
"""
import asyncio
import re
from pathlib import Path

import cognee
import memory

NOTES = Path(__file__).resolve().parent.parent / "docs" / "syllabus"

# (display topic, notes file, exact "## heading" to extract)
SUBSET = [
    ("Fluid Mechanics", "03_mechanical_engineering.md", "Fluid Mechanics"),
    ("Heat Transfer", "03_mechanical_engineering.md", "Heat Transfer"),
    ("Safety & Protection", "04_electrical_engineering.md", "Safety & Protection"),
    ("Circuit Protection", "04_electrical_engineering.md", "Circuit Protection"),
    ("Semiconductors", "05_electronic_engineering.md", "Semiconductors"),
    ("Diodes", "05_electronic_engineering.md", "Diodes"),
]


def extract_section(filename: str, heading: str) -> str:
    text = (NOTES / filename).read_text(encoding="utf-8")
    pattern = re.compile(
        rf"^##\s+{re.escape(heading)}\s*$(.*?)(?=^##\s|\Z)",
        re.MULTILINE | re.DOTALL,
    )
    m = pattern.search(text)
    return m.group(1).strip() if m else ""


async def main():
    print(">>> pruning for a clean demo state")
    await cognee.prune.prune_data()
    await cognee.prune.prune_system(metadata=True)

    seeded = 0
    for topic, filename, heading in SUBSET:
        body = extract_section(filename, heading)
        if not body:
            print(f"!! SKIP {topic}: '## {heading}' not found in {filename}")
            continue
        # Trim to keep cognify prompts under Groq's free 12K tokens/min cap.
        # The top of each section holds the core definitions/formulas — the most
        # quizzable material — so a head-trim preserves grounding quality.
        if len(body) > 1800:
            body = body[:1800].rsplit("\n", 1)[0]
        print(f">>> remember: {topic}  ({len(body)} chars)")
        await memory.ingest_syllabus_topic(topic, body)
        seeded += 1
    print(f">>> done. syllabus dataset seeded with {seeded} topics.")


if __name__ == "__main__":
    asyncio.run(main())
