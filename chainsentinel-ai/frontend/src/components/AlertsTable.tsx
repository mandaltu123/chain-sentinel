"use client";

import { AlertItem } from "../lib/types";

export default function AlertsTable({
  alerts,
  newAlertIds
}: {
  alerts: AlertItem[];
  newAlertIds: Set<string>;
}) {
  return (
    <div className="rounded-xl bg-panel-light p-4">
      <div className="text-sm uppercase text-slate-400">Recent Alerts</div>
      <table className="w-full mt-4 text-sm">
        <thead className="text-slate-500">
          <tr>
            <th className="text-left py-2">Type</th>
            <th className="text-left py-2">Contract</th>
            <th className="text-left py-2">Wallet</th>
            <th className="text-left py-2">Risk</th>
            <th className="text-left py-2">Severity</th>
            <th className="text-left py-2">Description</th>
          </tr>
        </thead>
        <tbody>
          {alerts.map((alert) => (
            <tr
              key={alert.alert_id}
              className={`border-t border-slate-800 ${
                newAlertIds.has(alert.alert_id) ? "animate-slide-in flash-alert" : ""
              }`}
            >
              <td className="py-2 text-slate-300">{alert.alert_type}</td>
              <td className="py-2 text-slate-300">{alert.contract_address || "-"}</td>
              <td className="py-2 text-slate-300">{alert.wallet_address || "-"}</td>
              <td className="py-2 text-slate-300">{alert.risk_score}</td>
              <td className="py-2 text-slate-300">{alert.severity}</td>
              <td className="py-2 text-slate-400">{alert.description}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
