"use client";

import { useState } from "react";
import { API_BASE } from "../../lib/api";

export default function MevPage() {
  const [result, setResult] = useState<any>(null);

  const detect = async () => {
    const res = await fetch(`${API_BASE}/detect/mev`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        sequence: [
          { role: "attacker_buy" },
          { role: "victim_buy" },
          { role: "attacker_sell" }
        ]
      })
    });
    setResult(await res.json());
  };

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-semibold">MEV Attack Monitor</h1>
        <p className="text-slate-400">Detect sandwich attacks based on transaction ordering.</p>
      </div>
      <button className="px-4 py-2 bg-indigo-600 rounded-lg text-white" onClick={detect}>
        Detect MEV Sandwich
      </button>
      {result && (
        <div className="rounded-xl bg-panel-light p-4">
          <pre className="text-slate-300 mt-2 text-sm whitespace-pre-wrap">{JSON.stringify(result, null, 2)}</pre>
        </div>
      )}
    </div>
  );
}
