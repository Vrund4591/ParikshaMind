import { useEffect, useState } from "react";

const API = "http://localhost:8000";

export default function App() {
  const [health, setHealth] = useState("checking…");

  useEffect(() => {
    fetch(`${API}/health`)
      .then((r) => r.json())
      .then((d) => setHealth(d.status))
      .catch(() => setHealth("backend offline — start uvicorn on :8000"));
  }, []);

  return (
    <div style={{ fontFamily: "system-ui, sans-serif", maxWidth: 680, margin: "4rem auto", padding: "0 1rem" }}>
      <h1>ParikshaMind 🧠</h1>
      <p style={{ color: "#555" }}>Adaptive GSSSB exam tutor with Cognee memory — it remembers where you left off.</p>
      <p>
        Backend:{" "}
        <b style={{ color: health === "ok" ? "#1a7f37" : "#b00" }}>{health}</b>
      </p>
      <p style={{ color: "#999", marginTop: "2rem" }}>Quiz UI lands next (Day 4 in the plan).</p>
    </div>
  );
}
