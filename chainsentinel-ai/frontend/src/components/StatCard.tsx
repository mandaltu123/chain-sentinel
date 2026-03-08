export default function StatCard({ title, value, subtitle }: { title: string; value: string; subtitle: string }) {
  return (
    <div className="rounded-xl bg-panel-light p-4 shadow">
      <div className="text-xs uppercase text-slate-400">{title}</div>
      <div className="text-2xl font-semibold text-white mt-2">{value}</div>
      <div className="text-sm text-slate-500 mt-1">{subtitle}</div>
    </div>
  );
}
