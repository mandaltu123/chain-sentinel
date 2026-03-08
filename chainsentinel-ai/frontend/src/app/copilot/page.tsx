"use client";

import { useState } from "react";
import { sendCopilot } from "../../lib/api";

export default function CopilotPage() {
  const [question, setQuestion] = useState("");
  const [answer, setAnswer] = useState<string | null>(null);

  const ask = async () => {
    const data = await sendCopilot(question);
    setAnswer(data.answer);
  };

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-semibold">AI Security Copilot</h1>
        <p className="text-slate-400">Ask about contract safety, wallets, or MEV attacks.</p>
      </div>
      <div className="rounded-xl bg-panel-light p-4">
        <textarea
          className="w-full h-28 bg-slate-900 text-slate-200 p-3 rounded-lg"
          value={question}
          onChange={(e) => setQuestion(e.target.value)}
          placeholder="Is this contract safe? Explain wallet risk..."
        />
        <button className="mt-3 px-4 py-2 bg-indigo-600 rounded-lg text-white" onClick={ask}>
          Ask Copilot
        </button>
      </div>
      {answer && (
        <div className="rounded-xl bg-panel-light p-4">
          <div className="text-sm uppercase text-slate-400">Answer</div>
          <p className="text-slate-300 mt-2">{answer}</p>
        </div>
      )}
    </div>
  );
}
