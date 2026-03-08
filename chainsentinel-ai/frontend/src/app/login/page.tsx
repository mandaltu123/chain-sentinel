"use client";

import { useState } from "react";
import { useRouter } from "next/navigation";

export default function LoginPage() {
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [status, setStatus] = useState<string | null>(null);
  const router = useRouter();

  const login = async () => {
    if (email === "admin@4321" && password === "admin123") {
      localStorage.setItem("chainsentinel_auth", "true");
      setStatus("Access granted. Redirecting...");
      setTimeout(() => router.replace("/dashboard"), 600);
      return;
    }
    setStatus("Invalid credentials.");
  };

  return (
    <div className="min-h-screen flex items-center justify-center bg-gradient-to-br from-slate-950 via-slate-900 to-indigo-950 relative overflow-hidden">
      <div className="absolute inset-0 opacity-30">
        <div className="absolute -top-32 -left-32 h-96 w-96 bg-indigo-500/30 blur-3xl rounded-full animate-pulse" />
        <div className="absolute bottom-0 right-0 h-96 w-96 bg-cyan-500/20 blur-3xl rounded-full animate-pulse" />
      </div>
      <div className="relative w-full max-w-md bg-white/5 backdrop-blur-xl border border-white/10 rounded-2xl p-8 shadow-2xl">
        <div className="text-sm uppercase tracking-widest text-indigo-300">ChainSentinel AI</div>
        <h1 className="text-2xl font-semibold mt-2">Security Operations Login</h1>
        <p className="text-slate-400 text-sm mt-2">
          Enter your admin credentials to access the cybersecurity dashboard.
        </p>
        <div className="mt-6 space-y-4">
          <input
            className="w-full bg-slate-900/80 text-slate-200 p-3 rounded-lg border border-slate-700"
            placeholder="Email"
            value={email}
            onChange={(e) => setEmail(e.target.value)}
          />
          <input
            className="w-full bg-slate-900/80 text-slate-200 p-3 rounded-lg border border-slate-700"
            placeholder="Password"
            type="password"
            value={password}
            onChange={(e) => setPassword(e.target.value)}
          />
          <button
            className="w-full bg-gradient-to-r from-indigo-600 to-cyan-500 py-2 rounded-lg text-white font-semibold"
            onClick={login}
          >
            Access Console
          </button>
          {status && <div className="text-sm text-slate-300">{status}</div>}
        </div>
        <div className="mt-6 text-xs text-slate-500">
          Demo access only. Authorized for hackathon showcase.
        </div>
      </div>
    </div>
  );
}
