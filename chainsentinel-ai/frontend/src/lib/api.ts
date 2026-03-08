export const API_BASE = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8010";

export async function fetchMetrics() {
  const res = await fetch(`${API_BASE}/metrics`);
  return res.json();
}

export async function fetchAlerts() {
  const res = await fetch(`${API_BASE}/alerts`);
  return res.json();
}

export async function runSimulation(name: string) {
  const res = await fetch(`${API_BASE}/simulate/${name}`, { method: "POST" });
  return res.json();
}

export async function ingestDemo() {
  const res = await fetch(`${API_BASE}/demo/ingest`, { method: "POST" });
  return res.json();
}

export async function sendCopilot(question: string) {
  const res = await fetch(`${API_BASE}/copilot`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ question })
  });
  return res.json();
}
