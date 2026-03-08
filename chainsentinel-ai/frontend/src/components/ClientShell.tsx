"use client";

import Link from "next/link";
import { usePathname, useRouter } from "next/navigation";
import { useEffect } from "react";

const navItems = [
  { href: "/dashboard", label: "Dashboard" },
  { href: "/contracts", label: "Contract Risk" },
  { href: "/wallets", label: "Wallet Risk" },
  { href: "/mev", label: "MEV Monitor" },
  { href: "/network", label: "Scam Network" },
  { href: "/simulation", label: "Fraud Simulation" },
  { href: "/copilot", label: "AI Copilot" },
];

export default function ClientShell({ children }: { children: React.ReactNode }) {
  const router = useRouter();
  const pathname = usePathname();

  useEffect(() => {
    if (pathname === "/login") return;
    const isAuthed = localStorage.getItem("chainsentinel_auth") === "true";
    if (!isAuthed) {
      router.replace("/login");
    }
  }, [pathname, router]);

  if (pathname === "/login") {
    return <>{children}</>;
  }

  return (
    <div className="flex">
      <aside className="w-64 bg-panel min-h-screen px-6 py-8">
        <div className="text-xl font-semibold text-white">ChainSentinel AI</div>
        <div className="text-xs uppercase tracking-widest text-slate-400 mt-2">Security Ops</div>
        <nav className="mt-8 space-y-3">
          {navItems.map((item) => (
            <Link
              key={item.href}
              href={item.href}
              className="block rounded-lg px-3 py-2 text-slate-300 hover:bg-slate-800 hover:text-white"
            >
              {item.label}
            </Link>
          ))}
        </nav>
      </aside>
      <main className="flex-1 bg-slate-950 p-8">{children}</main>
    </div>
  );
}
