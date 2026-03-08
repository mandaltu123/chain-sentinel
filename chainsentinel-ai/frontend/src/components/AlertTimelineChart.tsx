"use client";

import { AlertItem } from "../lib/types";
import { Line, LineChart, ResponsiveContainer, Tooltip, XAxis, YAxis } from "recharts";

function bucketTime(timestamp: string) {
  const date = new Date(timestamp);
  return `${date.getHours().toString().padStart(2, "0")}:00`;
}

export default function AlertTimelineChart({ alerts }: { alerts: AlertItem[] }) {
  const buckets: Record<string, number> = {};
  alerts.forEach((alert) => {
    const key = bucketTime(alert.timestamp);
    buckets[key] = (buckets[key] || 0) + 1;
  });
  const data = Object.keys(buckets)
    .sort()
    .map((key) => ({ name: key, value: buckets[key] }));

  return (
    <div className="rounded-xl bg-panel-light p-4 h-64">
      <div className="text-sm uppercase text-slate-400">Alert Timeline</div>
      <div className="mt-4 h-44">
        <ResponsiveContainer width="100%" height="100%">
          <LineChart data={data}>
            <XAxis dataKey="name" stroke="#64748b" />
            <YAxis stroke="#64748b" allowDecimals={false} />
            <Tooltip />
            <Line type="monotone" dataKey="value" stroke="#38bdf8" strokeWidth={2} />
          </LineChart>
        </ResponsiveContainer>
      </div>
    </div>
  );
}
