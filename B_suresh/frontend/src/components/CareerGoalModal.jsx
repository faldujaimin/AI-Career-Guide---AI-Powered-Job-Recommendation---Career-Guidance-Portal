import React, { useState } from 'react';
import api from '../services/api';
import { Target, X, Check, Sparkles } from 'lucide-react';

export const CareerGoalModal = ({ currentRole, currentExp, onClose, onSave }) => {
  const [targetRole, setTargetRole] = useState(currentRole || 'Software Developer');
  const [expLevel, setExpLevel] = useState(currentExp || 'Fresher');
  const [saving, setSaving] = useState(false);
  const [successMsg, setSuccessMsg] = useState('');

  const seedRoles = [
    { title: "Software Developer", category: "Core Software Engineering" },
    { title: "Backend Developer", category: "Server & API Architecture" },
    { title: "Python Developer", category: "Scripting & Backend" },
    { title: "Frontend Developer", category: "Web Applications & UI/UX" },
    { title: "Full Stack Developer", category: "Frontend + Backend Integration" },
    { title: "Machine Learning Engineer", category: "AI & Predictive Models" },
    { title: "AI Engineer", category: "LLMs, RAG & Neural Networks" },
    { title: "Data Scientist", category: "Analytics & Statistics" },
    { title: "Data Analyst", category: "BI Dashboards & SQL" },
    { title: "DevOps Engineer", category: "CI/CD, Docker & Infrastructure" },
    { title: "Cloud Engineer", category: "AWS / Azure Cloud Systems" },
  ];

  const handleSave = async (e) => {
    e.preventDefault();
    setSaving(true);
    setSuccessMsg('');

    try {
      await api.put('/profile', {
        target_role: targetRole,
        experience_level: expLevel
      });
      setSuccessMsg(`Target career goal updated to ${targetRole}!`);
      setTimeout(() => {
        if (onSave) onSave(targetRole);
        onClose();
      }, 800);
    } catch (err) {
      alert('Failed to update career goal.');
    } finally {
      setSaving(false);
    }
  };

  return (
    <div className="fixed inset-0 z-50 flex items-center justify-center p-4 bg-slate-950/80 backdrop-blur-sm animate-fade-in">
      <div className="glass-panel w-full max-w-lg p-6 sm:p-8 space-y-6 bg-slate-900 border border-slate-800 shadow-2xl relative">
        
        {/* Close Button */}
        <button 
          onClick={onClose}
          className="absolute top-4 right-4 p-2 rounded-xl bg-slate-800 hover:bg-slate-700 text-slate-400 hover:text-white transition-all"
        >
          <X className="w-4 h-4" />
        </button>

        {/* Modal Header */}
        <div className="space-y-2">
          <div className="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-blue-950/80 border border-blue-800/60 text-blue-300 text-xs font-semibold uppercase">
            <Target className="w-3.5 h-3.5 text-blue-400" /> Career Goal Selection
          </div>
          <h2 className="text-2xl font-black text-white">Update Target Career Goal</h2>
          <p className="text-xs text-slate-400">Select your target career path to recalculate skill gaps and personalized job match scores.</p>
        </div>

        {successMsg ? (
          <div className="p-4 rounded-xl bg-emerald-950/80 border border-emerald-800 text-emerald-300 font-bold text-xs flex items-center gap-2">
            <Check className="w-4 h-4 text-emerald-400" /> {successMsg}
          </div>
        ) : (
          <form onSubmit={handleSave} className="space-y-5">
            
            {/* Target Role Dropdown */}
            <div className="space-y-1.5">
              <label className="block text-xs font-bold uppercase tracking-wider text-slate-300">
                Target Role
              </label>
              <select
                value={targetRole}
                onChange={(e) => setTargetRole(e.target.value)}
                className="w-full bg-slate-950 text-white font-bold text-sm p-3 rounded-xl border border-slate-800 focus:outline-none focus:border-blue-500"
              >
                {seedRoles.map((r) => (
                  <option key={r.title} value={r.title}>
                    {r.title} ({r.category})
                  </option>
                ))}
              </select>
            </div>

            {/* Experience Level */}
            <div className="space-y-1.5">
              <label className="block text-xs font-bold uppercase tracking-wider text-slate-300">
                Experience Level
              </label>
              <select
                value={expLevel}
                onChange={(e) => setExpLevel(e.target.value)}
                className="w-full bg-slate-950 text-white font-bold text-xs p-3 rounded-xl border border-slate-800 focus:outline-none focus:border-blue-500"
              >
                <option value="Fresher">Fresher (0-1 yrs)</option>
                <option value="Fresher with Internship">Fresher with Internship</option>
                <option value="Experienced (1-3 yrs)">Experienced (1-3 yrs)</option>
                <option value="Senior (3+ yrs)">Senior (3+ yrs)</option>
              </select>
            </div>

            {/* Action Buttons */}
            <div className="flex items-center justify-end gap-3 pt-4 border-t border-slate-800">
              <button
                type="button"
                onClick={onClose}
                className="px-4 py-2.5 rounded-xl text-xs font-bold text-slate-400 hover:text-white bg-slate-800 hover:bg-slate-700 transition-all"
              >
                Cancel
              </button>
              <button
                type="submit"
                disabled={saving}
                className="px-6 py-2.5 rounded-xl text-xs font-bold bg-gradient-to-r from-blue-600 to-indigo-600 hover:from-blue-500 hover:to-indigo-500 text-white shadow-md shadow-blue-600/25 flex items-center gap-1.5 transition-all"
              >
                <Sparkles className="w-3.5 h-3.5" />
                {saving ? 'Updating...' : 'Save & Update Recommendations'}
              </button>
            </div>

          </form>
        )}

      </div>
    </div>
  );
};
