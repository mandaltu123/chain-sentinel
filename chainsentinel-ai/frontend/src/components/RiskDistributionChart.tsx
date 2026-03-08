"use client";

import { AlertItem } from "../lib/types";
import { Bar, BarChart, ResponsiveContainer, Tooltip, XAxis, YAxis } from "recharts";

export default function RiskDistributionChart({ alerts }: { alerts: AlertItem[] }) {
  const buckets = {
    Low: alerts.filter((a) => a.risk_score < 40).length,
    Medium: alerts.filter((a) => a.risk_score >= 40 && a.risk_score < 70).length,
    High: alerts.filter((a) => a.risk_score >= 70).length,
  };
  const data = Object.entries(buckets).map(([name, value]) => ({ name, value }));

  return (
    <div className="rounded-xl bg-panel-light p-4 h-64">
      <div className="text-sm uppercase text-slate-400">Risk Score Distribution</div>
      <div className="mt-4 h-44">
        <ResponsiveContainer width="100%" height="100%">
          <BarChart data={data}>
            <XAxis dataKey="name" stroke="#64748b" />
            <YAxis stroke="#64748b" allowDecimals={false} />
            <Tooltip />
            <Bar dataKey="value" fill="#f97316" radius={[4, 4, 0, 0]} />
          </BarChart>
        </ResponsiveContainer>
      </div>
    </div>
  );
}
