"use client";

import { AlertItem } from "../lib/types";

export default function WalletLeaderboard({ alerts }: { alerts: AlertItem[] }) {
  const wallets = alerts
    .filter((a) => a.wallet_address)
    .slice(0, 5);

  return (
    <div className="rounded-xl bg-panel-light p-4">
      <div className="text-sm uppercase text-slate-400">Wallet Risk Leaderboard</div>
      <div className="mt-4 space-y-2">
        {wallets.length === 0 && <div className="text-slate-500 text-sm">No wallet alerts yet.</div>}
        {wallets.map((alert) => (
          <div key={alert.alert_id} className="flex items-center justify-between text-sm">
            <span className="text-slate-300 truncate">{alert.wallet_address}</span>
            <span className="text-indigo-300 font-semibold">{alert.risk_score}</span>
          </div>
        ))}
      </div>
    </div>
  );
}
