"""Pre-generated question bank — instant, token-free quiz serving.

Quizzes are generated ONCE (offline, via build_bank.py using Cognee grounded
search) and cached to question_bank.json. At runtime we serve from the cache so
loading a quiz costs zero LLM tokens — important on a free-tier budget. The
adaptive part (which topic, the "Welcome back" summary) still uses Cognee recall.
"""

import json
import random
from pathlib import Path

BANK_PATH = Path(__file__).resolve().parent / "question_bank.json"


def load_bank() -> dict[str, list[dict]]:
    if BANK_PATH.exists():
        try:
            return json.loads(BANK_PATH.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            return {}
    return {}


def save_bank(bank: dict[str, list[dict]]) -> None:
    BANK_PATH.write_text(json.dumps(bank, indent=2, ensure_ascii=False), encoding="utf-8")


def get_questions(topic: str, n: int) -> list[dict]:
    """Return up to n questions for a topic from the cached bank (random sample
    for variety across sessions). Empty list if the bank has nothing for it."""
    pool = load_bank().get(topic, [])
    if not pool:
        return []
    return random.sample(pool, n) if len(pool) > n else list(pool)
