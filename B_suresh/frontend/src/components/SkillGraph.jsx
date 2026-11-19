import React from 'react';
import { CheckCircle2, Circle, AlertCircle, Lock, ArrowDown } from 'lucide-react';

export const SkillGraph = ({ nodes, edges, onNodeClick }) => {
  if (!nodes || nodes.length === 0) return null;

  const getNodeColor = (node) => {
    if (node.status === 'mastered') {
      return 'bg-emerald-950/90 border-emerald-600 text-emerald-200 shadow-emerald-500/10';
    } else if (node.status === 'learning') {
      return 'bg-blue-950/90 border-blue-500 text-blue-200 shadow-blue-500/20 ring-2 ring-blue-500/30';
    } else if (node.status === 'needs_improvement') {
      return 'bg-amber-950/90 border-amber-600 text-amber-200';
    } else {
      return node.unlocked 
        ? 'bg-rose-950/80 border-rose-700 text-rose-200 hover:border-rose-500'
        : 'bg-slate-900/60 border-slate-800 text-slate-500 opacity-60';
    }
  };

  return (
    <div className="p-6 bg-slate-950/80 rounded-2xl border border-slate-800/80 space-y-6 overflow-x-auto">
      <div className="flex items-center justify-between border-b border-slate-800/80 pb-3">
        <div className="text-xs font-bold uppercase tracking-wider text-slate-400">
          Interactive Skill Dependency Graph
        </div>
        <div className="flex items-center gap-3 text-[11px] font-semibold">
          <span className="flex items-center gap-1 text-emerald-400">🟢 Mastered</span>
          <span className="flex items-center gap-1 text-blue-400">🔵 Learning</span>
          <span className="flex items-center gap-1 text-amber-400">🟡 Needs Work</span>
          <span className="flex items-center gap-1 text-rose-400">🔴 Missing</span>
        </div>
      </div>

      {/* Visual Nodes Grid */}
      <div className="flex flex-col items-center space-y-6 min-w-[600px] py-4">
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4 w-full">
          {nodes.map((node) => (
            <div
              key={node.id}
              onClick={() => onNodeClick(node)}
              className={`p-4 rounded-xl border cursor-pointer transition-all duration-300 hover:scale-102 flex items-start justify-between gap-3 ${getNodeColor(node)}`}
            >
              <div className="space-y-1">
                <div className="flex items-center gap-1.5">
                  <span className="text-xs font-bold uppercase tracking-wider opacity-80">{node.category}</span>
                </div>
                <h4 className="font-extrabold text-sm">{node.name}</h4>
                
                <div className="flex items-center gap-2 pt-1 text-[11px]">
                  <span className="px-2 py-0.5 rounded bg-slate-900/60 border border-slate-800 font-medium">
                    {node.difficulty}
                  </span>
                  {node.priority === 'HIGH' && (
                    <span className="px-2 py-0.5 rounded bg-rose-950 text-rose-300 border border-rose-800 font-extrabold">
                      HIGH PRIORITY
                    </span>
                  )}
                </div>
              </div>

              <div className="shrink-0 mt-1">
                {node.status === 'mastered' ? (
                  <CheckCircle2 className="w-5 h-5 text-emerald-400" />
                ) : !node.unlocked ? (
                  <Lock className="w-4 h-4 text-slate-500" />
                ) : (
                  <Circle className="w-5 h-5 text-slate-400" />
                )}
              </div>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
};
