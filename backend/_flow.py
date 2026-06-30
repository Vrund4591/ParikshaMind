"""Dev integration test: exercise the full API flow in-process.
Run from backend/:  .venv/bin/python _flow.py
"""
from fastapi.testclient import TestClient

import main

c = TestClient(main.app)

print("health:", c.get("/health").json())

r = c.post("/session/start", json={"user_id": "demo", "topic": "Heat Transfer", "n": 3})
print("start status:", r.status_code)
data = r.json()
print(
    "topic:", data.get("topic"),
    "| welcome_back:", repr(data.get("welcome_back", ""))[:80],
    "| #Q:", len(data.get("questions", [])),
)
sid = data["session_id"]
for q in data["questions"]:
    a = c.post("/answer", json={"session_id": sid, "question_id": q["id"], "choice": 0}).json()
    print(f"  Q{q['id']} choice=0 -> correct={a['correct']} (answer={a['correct_index']})")

end = c.post("/session/end", json={"session_id": sid}).json()
print("end:", end)
print("progress(demo):", c.get("/progress/demo").json())
