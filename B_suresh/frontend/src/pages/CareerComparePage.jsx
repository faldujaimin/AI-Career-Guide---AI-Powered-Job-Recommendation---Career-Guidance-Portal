import React, { useState, useEffect } from 'react';
import api from '../services/api';
import { Layers, CheckCircle2, DollarSign, TrendingUp, Sparkles, BookOpen, ArrowLeft } from 'lucide-react';

export const CareerComparePage = ({ setActiveTab }) => {
  const [roles, setRoles] = useState([]);
  const [selectedRoleIds, setSelectedRoleIds] = useState([1, 2]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchCareerRoles();
  }, []);

  const fetchCareerRoles = async () => {
    try {
      const res = await api.get('/career/roles');
      setRoles(res.data);
    } catch (err) {
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  const toggleSelectRole = (id) => {
    if (selectedRoleIds.includes(id)) {
      if (selectedRoleIds.length > 1) {
        setSelectedRoleIds(prev => prev.filter(rId => rId !== id));
      }
    } else {
      if (selectedRoleIds.length < 3) {
        setSelectedRoleIds(prev => [...prev, id]);
      }
    }
  };

  if (loading) return <div className="text-center py-12 text-slate-400">Loading career comparison...</div>;

  const comparedRoles = roles.filter(r => selectedRoleIds.includes(r.id));

  return (
    <div className="space-y-8 pb-12 max-w-6xl mx-auto">

      {/* Back Button */}
      <button
        onClick={() => setActiveTab('dashboard')}
        className="inline-flex items-center gap-2 px-4 py-2 rounded-xl text-xs font-bold text-slate-300 hover:text-white bg-slate-900 hover:bg-slate-800 border border-slate-800 hover:border-slate-700 transition-all group"
      >
        <ArrowLeft className="w-3.5 h-3.5 group-hover:-translate-x-0.5 transition-transform" />
        Back to Dashboard
      </button>

      {/* Header */}
      <div className="glass-panel p-6 space-y-4">
        <div>
          <div className="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-blue-950/80 border border-blue-800/60 text-blue-300 text-xs font-semibold uppercase mb-2">
            <Sparkles className="w-3.5 h-3.5 text-blue-400" /> Career Path Matrix
          </div>
          <h1 className="text-3xl font-black text-white">Career Path Comparison</h1>
          <p className="text-xs text-slate-400 mt-1">Compare required skills, responsibilities, average salary, and portfolio expectations side-by-side.</p>
        </div>

        {/* Role Selectors */}
        <div className="flex flex-wrap items-center gap-2">
          <span className="text-xs font-bold text-slate-400">Select up to 3 roles:</span>
          {roles.map(r => {
            const isSelected = selectedRoleIds.includes(r.id);
            return (
              <button
                key={r.id}
                onClick={() => toggleSelectRole(r.id)}
                className={`px-3.5 py-1.5 rounded-xl text-xs font-bold border transition-all ${
                  isSelected
                    ? 'bg-blue-600 text-white border-blue-500 shadow-md shadow-blue-600/25'
                    : 'bg-slate-950 text-slate-400 hover:text-white border-slate-800'
                }`}
              >
                {isSelected ? '✓ ' : '+ '}{r.title}
              </button>
            );
          })}
        </div>
      </div>

      {/* Comparison Grid */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
        {comparedRoles.map(role => (
          <div key={role.id} className="glass-panel p-6 space-y-6 flex flex-col justify-between">
            <div className="space-y-4">
              
              {/* Title & Badge */}
              <div className="space-y-1">
                <span className="px-2.5 py-0.5 rounded text-[10px] font-bold uppercase tracking-wider bg-blue-950 text-blue-400 border border-blue-800">
                  {role.category}
                </span>
                <h3 className="text-2xl font-black text-white">{role.title}</h3>
                <p className="text-xs text-slate-400 leading-relaxed">{role.description}</p>
              </div>

              {/* Salary & Demand */}
              <div className="p-3 rounded-xl bg-slate-950 border border-slate-800 space-y-2">
                <div className="flex items-center justify-between text-xs">
                  <span className="text-slate-400">Average Salary:</span>
                  <span className="font-bold text-emerald-400">{role.avg_salary}</span>
                </div>
                <div className="flex items-center justify-between text-xs">
                  <span className="text-slate-400">Market Demand:</span>
                  <span className="font-bold text-indigo-400">{role.demand_level}</span>
                </div>
              </div>

              {/* Core Required Skills */}
              <div className="space-y-2">
                <div className="text-xs font-bold uppercase tracking-wider text-slate-300">Required Skills</div>
                <div className="flex flex-wrap gap-1.5">
                  {role.required_skills.map((sk, idx) => (
                    <span key={idx} className="px-2 py-0.5 rounded text-[11px] font-medium bg-slate-800 text-slate-200 border border-slate-700">
                      {sk}
                    </span>
                  ))}
                </div>
              </div>

              {/* Typical Responsibilities */}
              <div className="space-y-2">
                <div className="text-xs font-bold uppercase tracking-wider text-slate-300">Core Responsibilities</div>
                <ul className="space-y-1 text-xs text-slate-400">
                  {role.typical_responsibilities.map((resp, idx) => (
                    <li key={idx} className="flex items-start gap-1.5">
                      <span className="text-blue-400 font-bold">•</span>
                      <span>{resp}</span>
                    </li>
                  ))}
                </ul>
              </div>

              {/* Suggested Projects */}
              <div className="space-y-2">
                <div className="text-xs font-bold uppercase tracking-wider text-slate-300">Suggested Portfolio Projects</div>
                <div className="space-y-1 text-xs font-medium text-amber-300">
                  {role.suggested_projects.map((proj, idx) => (
                    <div key={idx} className="p-2 rounded-lg bg-amber-950/20 border border-amber-900/40">
                      📁 {proj}
                    </div>
                  ))}
                </div>
              </div>

            </div>
          </div>
        ))}
      </div>

    </div>
  );
};
