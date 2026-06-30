import { useState } from "react";
import "./index.css";

const API = "http://localhost:8000";
const TOPICS = [
  "Heat Transfer",
  "Fluid Mechanics",
  "Safety & Protection",
  "Circuit Protection",
  "Semiconductors",
  "Diodes",
];

export default function App() {
  const [stage, setStage] = useState("home"); // home | loading | quiz | results
  const [name, setName] = useState("demo");
  const [topic, setTopic] = useState(TOPICS[0]);
  const [session, setSession] = useState(null);
  const [idx, setIdx] = useState(0);
  const [selected, setSelected] = useState(null);
  const [feedback, setFeedback] = useState(null);
  const [score, setScore] = useState(0);
  const [results, setResults] = useState(null);
  const [error, setError] = useState("");
  const [resetMsg, setResetMsg] = useState("");

  async function startSession() {
    setError("");
    setStage("loading");
    try {
      const r = await fetch(`${API}/session/start`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ user_id: name || "demo", topic, n: 5 }),
      });
      if (!r.ok) throw new Error((await r.json()).detail || "Failed to start");
      const data = await r.json();
      setSession(data);
      setIdx(0);
      setScore(0);
      setSelected(null);
      setFeedback(null);
      setStage("quiz");
    } catch (e) {
      setError(String(e.message || e));
      setStage("home");
    }
  }

  async function resetProgress() {
    if (!name) return;
    setResetMsg("");
    await fetch(`${API}/reset/${encodeURIComponent(name)}`, { method: "POST" }).catch(() => {});
    setResetMsg(`Memory wiped for "${name}" — fresh start (forget()).`);
  }

  async function submitAnswer(choice) {
    if (feedback) return;
    setSelected(choice);
    const q = session.questions[idx];
    const r = await fetch(`${API}/answer`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ session_id: session.session_id, question_id: q.id, choice }),
    });
    const fb = await r.json();
    setFeedback(fb);
    if (fb.correct) setScore((s) => s + 1);
  }

  async function next() {
    if (idx + 1 < session.questions.length) {
      setIdx(idx + 1);
      setSelected(null);
      setFeedback(null);
      return;
    }
    setStage("loading");
    const r = await fetch(`${API}/session/end`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ session_id: session.session_id }),
    });
    setResults(await r.json());
    setStage("results");
  }

  if (stage === "loading") {
    return (
      <Shell>
        <div className="spinner" />
        <p className="tag" style={{ textAlign: "center" }}>Thinking with your memory…</p>
      </Shell>
    );
  }

  if (stage === "home") {
    return (
      <Shell>
        <h1>ParikshaMind 🧠</h1>
        <p className="tag">Your GSSSB exam tutor that remembers where you left off.</p>
        <label>
          Your name
          <input value={name} onChange={(e) => setName(e.target.value)} placeholder="e.g. vrund" />
        </label>
        <label>
          Topic
          <select value={topic} onChange={(e) => setTopic(e.target.value)}>
            {TOPICS.map((t) => (
              <option key={t}>{t}</option>
            ))}
          </select>
        </label>
        <button onClick={startSession}>Start session</button>
        <button className="ghost" onClick={resetProgress}>Reset my progress</button>
        {resetMsg && <p className="reset-msg">{resetMsg}</p>}
        {error && <p className="err">{error}</p>}
      </Shell>
    );
  }

  if (stage === "quiz") {
    const q = session.questions[idx];
    return (
      <Shell>
        {session.welcome_back && idx === 0 && (
          <div className="welcome">👋 <b>Welcome back!</b> {session.welcome_back}</div>
        )}
        {session.mastered?.length > 0 && idx === 0 && (
          <div className="mastered">✓ Mastered &amp; retired: {session.mastered.join(", ")}</div>
        )}
        <div className="progress">
          {session.topic} · Question {idx + 1} of {session.questions.length}
        </div>
        <h2 className="question">{q.question}</h2>
        <div className="options">
          {q.options.map((opt, i) => {
            let cls = "option";
            if (feedback) {
              if (i === feedback.correct_index) cls += " correct";
              else if (i === selected) cls += " wrong";
            }
            return (
              <button key={i} className={cls} disabled={!!feedback} onClick={() => submitAnswer(i)}>
                {opt}
              </button>
            );
          })}
        </div>
        {feedback && (
          <div className={`feedback ${feedback.correct ? "ok" : "no"}`}>
            <b>{feedback.correct ? "Correct ✓" : "Not quite ✗"}</b>
            <p>{feedback.explanation}</p>
            <button onClick={next}>
              {idx + 1 < session.questions.length ? "Next →" : "Finish session"}
            </button>
          </div>
        )}
      </Shell>
    );
  }

  // results
  return (
    <Shell>
      <h1>{results.mastered ? "Mastered! 🏆" : "Session complete"}</h1>
      <div className="score">
        {results.score} / {results.total}
      </div>
      <p className="tag">
        on <b>{results.topic}</b>. Your progress is saved to memory — next time I'll pick up exactly
        where you struggled.
      </p>
      <button onClick={() => setStage("home")}>Another round</button>
    </Shell>
  );
}

function Shell({ children }) {
  return <div className="shell">{children}</div>;
}
