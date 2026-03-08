"use client";

import { useState } from "react";
import { API_BASE } from "../../lib/api";

export default function ContractsPage() {
  const [bytecode, setBytecode] = useState("");
  const [result, setResult] = useState<any>(null);

  const analyze = async () => {
    const res = await fetch(`${API_BASE}/analyze/contract`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ bytecode })
    });
    setResult(await res.json());
  };

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-semibold">Contract Risk Monitor</h1>
        <p className="text-slate-400">Analyze smart contracts with ML risk scoring.</p>
      </div>
      <div className="rounded-xl bg-panel-light p-4">
        <textarea
          className="w-full h-32 bg-slate-900 text-slate-200 p-3 rounded-lg"
          placeholder="Paste contract bytecode..."
          value={bytecode}
          onChange={(e) => setBytecode(e.target.value)}
        />
        <button
          className="mt-3 px-4 py-2 bg-indigo-600 rounded-lg text-white"
          onClick={analyze}
        >
          Analyze Contract
        </button>
      </div>
      {result && (
        <div className="rounded-xl bg-panel-light p-4">
          <div className="text-sm uppercase text-slate-400">Analysis Result</div>
          <pre className="text-slate-300 mt-2 text-sm whitespace-pre-wrap">{JSON.stringify(result, null, 2)}</pre>
        </div>
      )}
    </div>
  );
}
