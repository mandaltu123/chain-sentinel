"use client";

import ReactFlow, { Background, Controls } from "reactflow";
import "reactflow/dist/style.css";

const nodes = [
  { id: "1", position: { x: 0, y: 0 }, data: { label: "Scam Wallet A" } },
  { id: "2", position: { x: 180, y: 80 }, data: { label: "Scam Wallet B" } },
  { id: "3", position: { x: 360, y: 0 }, data: { label: "Scam Contract" } },
];

const edges = [
  { id: "e1-2", source: "1", target: "2" },
  { id: "e2-3", source: "2", target: "3" },
];

export default function ScamGraph() {
  return (
    <div className="rounded-xl bg-panel-light p-4 h-80">
      <div className="text-sm uppercase text-slate-400">Scam Network Graph</div>
      <div className="mt-4 h-64">
        <ReactFlow nodes={nodes} edges={edges} fitView>
          <Background color="#334155" />
          <Controls />
        </ReactFlow>
      </div>
    </div>
  );
}
