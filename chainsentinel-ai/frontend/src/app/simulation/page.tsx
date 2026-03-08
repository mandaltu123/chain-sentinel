"use client";

import { useState } from "react";
import { runSimulation } from "../../lib/api";

const scenarios = [
  { key: "rugpull", label: "Simulate Rug Pull" },
  { key: "malicious_contract", label: "Simulate Malicious Contract" },
  { key: "scam_network", label: "Simulate Scam Wallet Network" },
  { key: "mev_sandwich", label: "Simulate MEV Sandwich" },
  { key: "predictive_attack", label: "Simulate Predictive Attack" },
];

export default function SimulationPage() {
  const [result, setResult] = useState<any>(null);
  const [timeline, setTimeline] = useState<string[]>([]);
  const [cinematic, setCinematic] = useState(false);

  const handleRun = async (key: string) => {
    const data = await runSimulation(key);
    setResult(data);
  };

  const runCinematicRugPull = async () => {
    setCinematic(true);
    setTimeline([]);
    const steps = [
      "New Token Contract Deployed",
      "Liquidity Added by Developer",
      "Developer Wallet Removes Liquidity",
      "Triggering contract risk alert...",
      "Triggering wallet risk alert...",
      "Triggering prediction alert...",
      "AI: Potential rug pull detected. Developer wallet removed liquidity shortly after launch.",
    ];
    for (const step of steps) {
      // eslint-disable-next-line no-await-in-loop
      await new Promise((resolve) => setTimeout(resolve, 800));
      setTimeline((prev) => [...prev, step]);
    }
    await runSimulation("rugpull");
    setCinematic(false);
  };

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-semibold">Fraud Simulation Panel</h1>
        <p className="text-slate-400">Generate synthetic fraud scenarios for live demos.</p>
      </div>
      <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
        {scenarios.map((scenario) => (
          <button
            key={scenario.key}
            className="px-4 py-3 bg-indigo-600 rounded-lg text-white"
            onClick={() => handleRun(scenario.key)}
          >
            {scenario.label}
          </button>
        ))}
        <button
          className="px-4 py-3 bg-red-600 rounded-lg text-white font-semibold"
          onClick={runCinematicRugPull}
          disabled={cinematic}
        >
          🚨 Simulate Rug Pull
        </button>
      </div>
      {timeline.length > 0 && (
        <div className="rounded-xl bg-panel-light p-4">
          <div className="text-sm uppercase text-slate-400">Cinematic Demo</div>
          <ul className="mt-3 space-y-2 text-slate-300">
            {timeline.map((step, idx) => (
              <li key={`${step}-${idx}`} className="animate-slide-in">
                {step}
              </li>
            ))}
          </ul>
        </div>
      )}
      {result && (
        <div className="rounded-xl bg-panel-light p-4">
          <pre className="text-slate-300 mt-2 text-sm whitespace-pre-wrap">{JSON.stringify(result, null, 2)}</pre>
        </div>
      )}
    </div>
  );
}
