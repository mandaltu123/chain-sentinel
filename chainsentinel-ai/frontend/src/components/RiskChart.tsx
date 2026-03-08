"use client";

import { Line, LineChart, ResponsiveContainer, Tooltip, XAxis, YAxis } from "recharts";

const sample = [
  { name: "09:00", value: 35 },
  { name: "10:00", value: 48 },
  { name: "11:00", value: 55 },
  { name: "12:00", value: 68 },
  { name: "13:00", value: 72 },
  { name: "14:00", value: 81 },
];

export default function RiskChart() {
  return (
    <div className="rounded-xl bg-panel-light p-4 h-64">
      <div className="text-sm uppercase text-slate-400">Risk Timeline</div>
      <div className="mt-4 h-44">
        <ResponsiveContainer width="100%" height="100%">
          <LineChart data={sample}>
            <XAxis dataKey="name" stroke="#64748b" />
            <YAxis stroke="#64748b" />
            <Tooltip />
            <Line type="monotone" dataKey="value" stroke="#6366f1" strokeWidth={2} />
          </LineChart>
        </ResponsiveContainer>
      </div>
    </div>
  );
}
