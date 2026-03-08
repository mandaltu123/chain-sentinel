"use client";

import { AlertItem } from "../lib/types";
import { Cell, Pie, PieChart, ResponsiveContainer, Tooltip } from "recharts";

const COLORS = ["#22d3ee", "#a855f7", "#f97316", "#10b981", "#ef4444", "#facc15"];

export default function AttackTypePieChart({ alerts }: { alerts: AlertItem[] }) {
  const counts: Record<string, number> = {};
  alerts.forEach((alert) => {
    counts[alert.alert_type] = (counts[alert.alert_type] || 0) + 1;
  });
  const data = Object.entries(counts).map(([name, value]) => ({ name, value }));

  return (
    <div className="rounded-xl bg-panel-light p-4 h-64">
      <div className="text-sm uppercase text-slate-400">Attack Type Mix</div>
      <div className="mt-4 h-44">
        <ResponsiveContainer width="100%" height="100%">
          <PieChart>
            <Pie data={data} dataKey="value" nameKey="name" outerRadius={70}>
              {data.map((_, index) => (
                <Cell key={`cell-${index}`} fill={COLORS[index % COLORS.length]} />
              ))}
            </Pie>
            <Tooltip />
          </PieChart>
        </ResponsiveContainer>
      </div>
    </div>
  );
}
