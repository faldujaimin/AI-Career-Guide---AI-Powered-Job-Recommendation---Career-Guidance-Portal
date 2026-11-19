import React, { useState } from 'react';
import { X, CheckCircle2, AlertTriangle, Sparkles, BookOpen, Briefcase, Award, ArrowRight } from 'lucide-react';

export const SkillNodeModal = ({ node, onClose, onUpdateStatus }) => {
  if (!node) return null;

  const [currentStatus, setCurrentStatus] = useState(node.status || 'missing');
  const [updating, setUpdating] = useState(false);

  const handleStatusChange = async (newStatus) => {
    setCurrentStatus(newStatus);
    setUpdating(true);
    try {
      await onUpdateStatus(node.name, newStatus);
    } catch (err) {
      console.error(err);
    } finally {
      setUpdating(false);
    }
  };

  const getStatusBadge = (st) => {
    switch (st) {
      case 'mastered': return { label: '🟢 Mastered', color: 'bg-emerald-950 text-emerald-300 border-emerald-800' };
      case 'learning': return { label: '🔵 Learning', color: 'bg-blue-950 text-blue-300 border-blue-800' };
      case 'needs_improvement': return { label: '🟡 Needs Improvement', color: 'bg-amber-950 text-amber-300 border-amber-800' };
      default: return { label: '🔴 Missing', color: 'bg-rose-950 text-rose-300 border-rose-800' };
    }
  };

  const badge = getStatusBadge(currentStatus);

  return (
    <div className="fixed inset-0 z-50 flex items-center justify-center p-4 bg-slate-950/80 backdrop-blur-md overflow-y-auto animate-fadeIn">
      <div className="relative w-full max-w-xl bg-slate-900 border border-slate-800 rounded-2xl shadow-2xl overflow-hidden my-8">
        
        {/* Header */}
        <div className="p-6 bg-gradient-to-r from-blue-950/40 via-indigo-950/40 to-slate-900 border-b border-slate-800 flex items-start justify-between">
          <div>
            <div className="flex items-center gap-2 text-xs font-semibold uppercase text-blue-400 mb-1">
              <span>{node.category}</span> • <span>{node.difficulty} Level</span>
            </div>
            <h2 className="text-2xl font-bold text-white flex items-center gap-2">
              {node.name}
            </h2>
          </div>

          <button
            onClick={onClose}
            className="p-2 rounded-xl bg-slate-800/80 text-slate-400 hover:text-white hover:bg-slate-700 transition-all"
          >
            <X className="w-5 h-5" />
          </button>
        </div>

        <div className="p-6 space-y-6 max-h-[75vh] overflow-y-auto">
          
          {/* Status & Priority Row */}
          <div className="flex flex-wrap items-center justify-between gap-4 p-4 rounded-xl bg-slate-950 border border-slate-800">
            <div>
              <div className="text-[11px] font-bold text-slate-400 uppercase tracking-wider mb-1">Current Status</div>
              <span className={`px-3 py-1 rounded-lg border text-xs font-bold ${badge.color}`}>
                {badge.label}
              </span>
            </div>

            <div>
              <div className="text-[11px] font-bold text-slate-400 uppercase tracking-wider mb-1">Learning Priority</div>
              <span className={`px-2.5 py-1 rounded-lg text-xs font-extrabold uppercase ${
                node.priority === 'HIGH' ? 'bg-rose-950 text-rose-300 border border-rose-800' : 'bg-slate-800 text-slate-300 border border-slate-700'
              }`}>
                {node.priority} Priority
              </span>
            </div>

            <div>
              <div className="text-[11px] font-bold text-slate-400 uppercase tracking-wider mb-1">Job Market Demand</div>
              <span className="text-xs font-bold text-emerald-400">
                {node.job_demand_percentage || 75}% of active jobs
              </span>
            </div>
          </div>

          {/* Interactive Status Update Selector */}
          <div className="space-y-2">
            <label className="block text-xs font-bold uppercase tracking-wider text-slate-300">Update Skill Status</label>
            <div className="grid grid-cols-2 sm:grid-cols-4 gap-2">
              {[
                { id: 'mastered', label: '🟢 Mastered' },
                { id: 'learning', label: '🔵 Learning' },
                { id: 'needs_improvement', label: '🟡 Improve' },
                { id: 'missing', label: '🔴 Missing' }
              ].map((st) => (
                <button
                  key={st.id}
                  onClick={() => handleStatusChange(st.id)}
                  className={`px-3 py-2 rounded-xl text-xs font-semibold border transition-all ${
                    currentStatus === st.id
                      ? 'bg-blue-600 text-white border-blue-500 shadow-md shadow-blue-600/25'
                      : 'bg-slate-950 text-slate-400 hover:text-slate-200 border-slate-800'
                  }`}
                >
                  {st.label}
                </button>
              ))}
            </div>
          </div>

          {/* Why Learn This? */}
          <div className="space-y-2">
            <h4 className="text-xs font-bold uppercase tracking-wider text-slate-300 flex items-center gap-1.5">
              <Sparkles className="w-4 h-4 text-blue-400" /> Why Learn {node.name}?
            </h4>
            <p className="text-xs text-slate-300 leading-relaxed bg-slate-950/60 p-3.5 rounded-xl border border-slate-800">
              {node.why_learn || `Essential ${node.category} technology required for scalable software engineering.`}
            </p>
          </div>

          {/* Prerequisites Check */}
          <div className="space-y-2">
            <h4 className="text-xs font-bold uppercase tracking-wider text-slate-300">Prerequisites</h4>
            {node.prerequisites && node.prerequisites.length > 0 ? (
              <div className="flex flex-wrap gap-2">
                {node.prerequisites.map((pr, idx) => (
                  <span key={idx} className="px-2.5 py-1 rounded-lg text-xs font-medium bg-slate-950 text-slate-300 border border-slate-800 flex items-center gap-1">
                    <CheckCircle2 className="w-3.5 h-3.5 text-emerald-400" /> {pr}
                  </span>
                ))}
              </div>
            ) : (
              <span className="text-xs text-slate-400">No prerequisites required — start directly!</span>
            )}
          </div>

        </div>

        {/* Modal Footer */}
        <div className="p-4 bg-slate-950 border-t border-slate-800 flex justify-end">
          <button
            onClick={onClose}
            className="px-5 py-2 rounded-xl text-xs font-bold bg-blue-600 hover:bg-blue-500 text-white shadow-md shadow-blue-600/25"
          >
            Done
          </button>
        </div>

      </div>
    </div>
  );
};
