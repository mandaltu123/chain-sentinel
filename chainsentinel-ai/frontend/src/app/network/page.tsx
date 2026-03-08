"use client";

import { useState } from "react";
import { API_BASE } from "../../lib/api";
import ScamGraph from "../../components/ScamGraph";

export default function NetworkPage() {
  const [result, setResult] = useState<any>(null);

  const detect = async () => {
    const res = await fetch(`${API_BASE}/detect/scam-network`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        edges: [
          { from: "0xA", to: "0xB" },
          { from: "0xB", to: "0xC" },
          { from: "0xC", to: "0xD" }
        ]
      })
    });
    setResult(await res.json());
  };

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-semibold">Scam Network Visualization</h1>
        <p className="text-slate-400">Graph intelligence for coordinated wallets.</p>
      </div>
      <ScamGraph />
      <button className="px-4 py-2 bg-indigo-600 rounded-lg text-white" onClick={detect}>
        Detect Scam Clusters
      </button>
      {result && (
        <div className="rounded-xl bg-panel-light p-4">
          <pre className="text-slate-300 mt-2 text-sm whitespace-pre-wrap">{JSON.stringify(result, null, 2)}</pre>
        </div>
      )}
    </div>
  );
}
