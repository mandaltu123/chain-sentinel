"use client";

import { useEffect, useMemo, useRef, useState } from "react";
import AlertTimelineChart from "../../components/AlertTimelineChart";
import AlertsTable from "../../components/AlertsTable";
import AttackTypePieChart from "../../components/AttackTypePieChart";
import RiskDistributionChart from "../../components/RiskDistributionChart";
import StatCard from "../../components/StatCard";
import WalletLeaderboard from "../../components/WalletLeaderboard";
import { fetchAlerts, fetchMetrics, ingestDemo, runSimulation } from "../../lib/api";
import { AlertItem, Metrics } from "../../lib/types";

const SIMULATION_KEYS = [
  "rugpull",
  "malicious_contract",
  "scam_network",
  "mev_sandwich",
  "predictive_attack",
];

export default function DashboardPage() {
  const [metrics, setMetrics] = useState<Metrics>({
    total_alerts: 0,
    high_risk_contracts: 0,
    suspicious_wallets: 0,
    mev_attacks: 0,
    predicted_attacks: 0,
  });
  const [alerts, setAlerts] = useState<AlertItem[]>([]);
  const [toast, setToast] = useState<string | null>(null);
  const [demoMode, setDemoMode] = useState(false);
  const prevAlertIds = useRef<Set<string>>(new Set());

  const newAlertIds = useMemo(() => {
    const current = new Set(alerts.map((a) => a.alert_id));
    const prev = prevAlertIds.current;
    const diff = new Set<string>();
    current.forEach((id) => {
      if (!prev.has(id)) diff.add(id);
    });
    prevAlertIds.current = current;
    return diff;
  }, [alerts]);

  const refresh = async () => {
    const [metricsData, alertsData] = await Promise.all([fetchMetrics(), fetchAlerts()]);
    setMetrics(metricsData);
    setAlerts(alertsData);
  };

  const handleIngest = async () => {
    const result = await ingestDemo();
    setToast(`Ingested ${result.ingested} demo alerts`);
    await refresh();
  };

  useEffect(() => {
    refresh();
    const interval = setInterval(refresh, 12000);
    return () => clearInterval(interval);
  }, []);

  useEffect(() => {
    if (!demoMode) return;
    const interval = setInterval(async () => {
      const key = SIMULATION_KEYS[Math.floor(Math.random() * SIMULATION_KEYS.length)];
      await runSimulation(key);
      await refresh();
    }, 10000);
    return () => clearInterval(interval);
  }, [demoMode]);

  useEffect(() => {
    if (!toast) return;
    const timer = setTimeout(() => setToast(null), 2500);
    return () => clearTimeout(timer);
  }, [toast]);

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-2xl font-semibold">Security Command Center</h1>
          <p className="text-slate-400">Real-time monitoring for BNB Chain risk.</p>
        </div>
        <div className="flex items-center gap-3">
          <button
            className="px-4 py-2 bg-indigo-600 rounded-lg text-white"
            onClick={handleIngest}
          >
            Ingest Demo Data
          </button>
          <button
            className={`px-4 py-2 rounded-lg border ${
              demoMode ? "bg-emerald-600 border-emerald-400" : "border-slate-700"
            }`}
            onClick={() => setDemoMode((prev) => !prev)}
          >
            Demo Mode {demoMode ? "On" : "Off"}
          </button>
        </div>
      </div>

      {toast && (
        <div className="rounded-lg bg-emerald-600/20 border border-emerald-500 px-4 py-2 text-sm">
          {toast}
        </div>
      )}

      <div className="grid grid-cols-1 md:grid-cols-5 gap-4">
        <StatCard title="Total Alerts" value={`${metrics.total_alerts}`} subtitle="All time" />
        <StatCard title="High Risk Contracts" value={`${metrics.high_risk_contracts}`} subtitle="Critical" />
        <StatCard title="Suspicious Wallets" value={`${metrics.suspicious_wallets}`} subtitle="Behavioral" />
        <StatCard title="MEV Attacks" value={`${metrics.mev_attacks}`} subtitle="Sandwiches" />
        <StatCard title="Predicted Attacks" value={`${metrics.predicted_attacks}`} subtitle="Early warnings" />
      </div>

      <div className="grid grid-cols-1 xl:grid-cols-2 gap-6">
        <AlertTimelineChart alerts={alerts} />
        <RiskDistributionChart alerts={alerts} />
      </div>

      <div className="grid grid-cols-1 xl:grid-cols-2 gap-6">
        <AttackTypePieChart alerts={alerts} />
        <WalletLeaderboard alerts={alerts} />
      </div>

      <AlertsTable alerts={alerts.slice(0, 10)} newAlertIds={newAlertIds} />
    </div>
  );
}
