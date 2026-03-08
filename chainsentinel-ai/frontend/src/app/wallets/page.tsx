"use client";

import { useState } from "react";
import { API_BASE } from "../../lib/api";

export default function WalletsPage() {
  const [wallet, setWallet] = useState("");
  const [result, setResult] = useState<any>(null);

  const analyze = async () => {
    const res = await fetch(`${API_BASE}/analyze/wallet`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        wallet,
        risky_contract_interactions: 2,
        token_deployments: 1,
        suspicious_trades: 3,
        liquidity_removals: 1
      })
    });
    setResult(await res.json());
  };

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-semibold">Wallet Risk Monitor</h1>
        <p className="text-slate-400">Behavioral scoring for suspicious wallets.</p>
      </div>
      <div className="rounded-xl bg-panel-light p-4">
        <input
          className="w-full bg-slate-900 text-slate-200 p-3 rounded-lg"
          placeholder="Wallet address"
          value={wallet}
          onChange={(e) => setWallet(e.target.value)}
        />
        <button className="mt-3 px-4 py-2 bg-indigo-600 rounded-lg text-white" onClick={analyze}>
          Score Wallet
        </button>
      </div>
      {result && (
        <div className="rounded-xl bg-panel-light p-4">
          <pre className="text-slate-300 mt-2 text-sm whitespace-pre-wrap">{JSON.stringify(result, null, 2)}</pre>
        </div>
      )}
    </div>
  );
}
