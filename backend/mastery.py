"""Per-learner mastered-topics store (persisted JSON).

A topic is 'mastered' when the learner scores full marks on it. Mastered topics
are surfaced in the UI and skipped by the adaptive topic suggestion, so the tutor
"never re-tests what you've mastered". Pairs with Cognee forget() (see the /reset
endpoint), which wipes a learner's graph memory entirely.
"""
import json
from pathlib import Path

MASTERY_PATH = Path(__file__).resolve().parent / "mastery.json"


def _load() -> dict[str, list[str]]:
    if MASTERY_PATH.exists():
        try:
            return json.loads(MASTERY_PATH.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            return {}
    return {}


def _save(data: dict[str, list[str]]) -> None:
    MASTERY_PATH.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")


def mark_mastered(user_id: str, topic: str) -> None:
    data = _load()
    topics = set(data.get(user_id, []))
    topics.add(topic)
    data[user_id] = sorted(topics)
    _save(data)


def get_mastered(user_id: str) -> list[str]:
    return _load().get(user_id, [])


def reset_user(user_id: str) -> None:
    data = _load()
    if data.pop(user_id, None) is not None:
        _save(data)
