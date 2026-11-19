import React, { useState, useEffect } from 'react';
import api from '../services/api';
import { SkillGraph } from '../components/SkillGraph';
import { SkillNodeModal } from '../components/SkillNodeModal';
import { 
  Sparkles, Compass, Map, Layers, CheckCircle2, AlertTriangle, 
  ArrowRight, BookOpen, RefreshCw, Layers3, Cpu, ArrowLeft
} from 'lucide-react';

export const SkillMapPage = ({ setActiveTab }) => {
  const [mapData, setMapData] = useState(null);
  const [loading, setLoading] = useState(true);
  const [selectedRole, setSelectedRole] = useState('Software Developer');
  const [selectedNode, setSelectedNode] = useState(null);
  const [mode, setMode] = useState('roadmap'); // "roadmap" or "switching"
  const [switchingData, setSwitchingData] = useState(null);
  const [multiPaths, setMultiPaths] = useState([]);

  const seedRoles = [
    "Software Developer", "Backend Developer", "Frontend Developer", "Full Stack Developer",
    "Python Developer", "Java Developer", "Machine Learning Engineer", "Data Scientist",
    "Data Analyst", "AI Engineer", "DevOps Engineer", "Cloud Engineer",
    "Cybersecurity Engineer", "Game Developer", "Mobile App Developer"
  ];

  useEffect(() => {
    fetchSkillMap(selectedRole);
    fetchMultiPaths();
  }, [selectedRole]);

  const fetchSkillMap = async (role) => {
    setLoading(true);
    try {
      const res = await api.get(`/skills/map?target_role=${encodeURIComponent(role)}`);
      setMapData(res.data);
    } catch (err) {
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  const fetchMultiPaths = async () => {
    try {
      const res = await api.get('/skills/multi-paths');
      setMultiPaths(res.data);
    } catch (err) {
      console.error(err);
    }
  };

  const fetchSwitchingAnalysis = async () => {
    try {
      const res = await api.get(`/skills/switching?target_role=${encodeURIComponent(selectedRole)}`);
      setSwitchingData(res.data);
    } catch (err) {
      console.error(err);
    }
  };

  const handleUpdateStatus = async (skillName, newStatus) => {
    try {
      await api.put('/skills/progress', { skill_name: skillName, status: newStatus });
      fetchSkillMap(selectedRole);
    } catch (err) {
      console.error(err);
    }
  };

  if (loading) {
    return (
      <div className="flex flex-col items-center justify-center min-h-[50vh] space-y-3">
        <div className="w-10 h-10 border-4 border-blue-500 border-t-transparent rounded-full animate-spin"></div>
        <p className="text-sm font-semibold text-slate-400">Generating dynamic AI Skill Map graph...</p>
      </div>
    );
  }

  const nodes = mapData?.nodes || [];
  const edges = mapData?.edges || [];
  const categoryProgress = mapData?.category_progress || [];
  const progressPct = mapData?.overall_progress_percentage || 0;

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

      {/* Top Banner & Mode Toggle */}
      <div className="glass-panel p-6 sm:p-8 space-y-6">
        
        <div className="flex flex-col md:flex-row md:items-center justify-between gap-4">
          <div>
            <div className="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-blue-950/80 border border-blue-800/60 text-blue-300 text-xs font-semibold uppercase mb-2">
              <Sparkles className="w-3.5 h-3.5 text-blue-400" /> Data-Driven AI Skill Map Engine
            </div>
            <h1 className="text-3xl font-black text-white">AI Skill Map & Roadmap</h1>
            <p className="text-xs text-slate-400 mt-1">Application-owned dependency graph built from our skill taxonomy, job demand statistics, and candidate profile.</p>
          </div>

          <div className="flex items-center gap-2 bg-slate-950 p-1.5 rounded-xl border border-slate-800 shrink-0">
            <button
              onClick={() => setMode('roadmap')}
              className={`px-4 py-2 rounded-lg text-xs font-bold transition-all ${
                mode === 'roadmap' ? 'bg-blue-600 text-white shadow-md' : 'text-slate-400 hover:text-white'
              }`}
            >
              Target Roadmap Graph
            </button>
            <button
              onClick={() => {
                setMode('switching');
                fetchSwitchingAnalysis();
              }}
              className={`px-4 py-2 rounded-lg text-xs font-bold transition-all ${
                mode === 'switching' ? 'bg-blue-600 text-white shadow-md' : 'text-slate-400 hover:text-white'
              }`}
            >
              Career Switching Analysis
            </button>
          </div>
        </div>

        {/* Target Role Selector Dropdown */}
        <div className="flex flex-col sm:flex-row items-center justify-between gap-4 pt-4 border-t border-slate-800/80">
          <div className="w-full sm:w-80">
            <label className="block text-xs font-bold uppercase tracking-wider text-slate-400 mb-1.5">Selected Target Career Goal</label>
            <select
              value={selectedRole}
              onChange={(e) => setSelectedRole(e.target.value)}
              className="w-full bg-slate-950 text-white font-bold text-sm p-3 rounded-xl border border-slate-800 focus:outline-none focus:border-blue-500"
            >
              {seedRoles.map(r => (
                <option key={r} value={r}>{r}</option>
              ))}
            </select>
          </div>

          {/* Overall Skill Progress Bar */}
          <div className="w-full sm:w-72 bg-slate-950 p-4 rounded-xl border border-slate-800 space-y-2">
            <div className="flex justify-between text-xs font-bold">
              <span className="text-slate-300">Target Role Skill Coverage</span>
              <span className="text-blue-400">{progressPct}%</span>
            </div>
            <div className="w-full h-2.5 bg-slate-800 rounded-full overflow-hidden">
              <div className="h-full bg-gradient-to-r from-blue-500 to-indigo-500 rounded-full transition-all duration-700" style={{ width: `${progressPct}%` }}></div>
            </div>
            <div className="flex justify-between text-[11px] text-slate-400 pt-0.5">
              <span>{mapData?.mastered_skills_count} Mastered</span>
              <span>{mapData?.missing_skills_count} Missing</span>
            </div>
          </div>
        </div>

      </div>

      {mode === 'roadmap' ? (
        <>
          {/* Category Progress Bars */}
          <div className="glass-panel p-6 space-y-4">
            <h3 className="text-sm font-bold uppercase tracking-wider text-slate-300">Category Progress Breakdown</h3>
            <div className="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-4 gap-4">
              {categoryProgress.map((cp, idx) => (
                <div key={idx} className="p-3.5 rounded-xl bg-slate-950/60 border border-slate-800 space-y-2">
                  <div className="flex justify-between text-xs font-semibold">
                    <span className="text-slate-300 line-clamp-1">{cp.category}</span>
                    <span className="text-blue-400">{cp.progress_percentage}%</span>
                  </div>
                  <div className="w-full h-1.5 bg-slate-800 rounded-full overflow-hidden">
                    <div className="h-full bg-blue-500 rounded-full" style={{ width: `${cp.progress_percentage}%` }}></div>
                  </div>
                  <div className="text-[10px] text-slate-400">
                    {cp.mastered_skills} / {cp.total_skills} skills mastered
                  </div>
                </div>
              ))}
            </div>
          </div>

          {/* Interactive Skill Graph */}
          <SkillGraph
            nodes={nodes}
            edges={edges}
            onNodeClick={(node) => setSelectedNode(node)}
          />

          {/* Grok AI Strategy Guidance Card */}
          <div className="glass-panel p-6 space-y-3 bg-gradient-to-r from-slate-900 via-indigo-950/20 to-slate-900 border border-indigo-900/40">
            <div className="flex items-center gap-2 text-xs font-bold uppercase text-indigo-400">
              <Cpu className="w-4 h-4" /> Grok AI Learning Strategy
            </div>
            <div className="text-xs text-slate-200 leading-relaxed whitespace-pre-line bg-slate-950/60 p-4 rounded-xl border border-slate-800/80 font-mono">
              {mapData?.grok_advice}
            </div>
          </div>

          {/* Multi-Role Option Compatibility Matrix */}
          <div className="glass-panel p-6 space-y-4">
            <h3 className="text-base font-bold text-white flex items-center gap-2">
              <Layers3 className="w-4 h-4 text-blue-400" /> Multi-Career Goal Compatibility Options
            </h3>
            <div className="grid grid-cols-1 sm:grid-cols-3 gap-4">
              {multiPaths.map((mp, idx) => (
                <div
                  key={idx}
                  onClick={() => setSelectedRole(mp.target_role)}
                  className={`p-4 rounded-xl border cursor-pointer transition-all ${
                    selectedRole === mp.target_role
                      ? 'bg-blue-950/80 border-blue-500 shadow-md shadow-blue-600/20'
                      : 'bg-slate-950 border-slate-800 hover:border-slate-700'
                  }`}
                >
                  <div className="flex items-center justify-between mb-2">
                    <h4 className="font-bold text-white text-sm">{mp.target_role}</h4>
                    <span className="text-xs font-bold text-blue-400">{mp.compatibility_percentage}%</span>
                  </div>
                  <div className="w-full h-1.5 bg-slate-800 rounded-full overflow-hidden mb-2">
                    <div className="h-full bg-blue-500 rounded-full" style={{ width: `${mp.compatibility_percentage}%` }}></div>
                  </div>
                  <div className="text-[11px] text-slate-400">
                    {mp.mastered_skills_count} mastered • {mp.missing_skills_count} missing
                  </div>
                </div>
              ))}
            </div>
          </div>
        </>
      ) : (
        /* Career Switching Mode */
        <div className="glass-panel p-6 space-y-6">
          <div>
            <h3 className="text-xl font-bold text-white">Career Transition Analysis</h3>
            <p className="text-xs text-slate-400">Analysis of transferable skills vs new required skills for transitioning to {selectedRole}</p>
          </div>

          <div className="grid grid-cols-1 sm:grid-cols-2 gap-6">
            
            {/* Transferable Skills */}
            <div className="p-5 rounded-xl bg-emerald-950/20 border border-emerald-900/40 space-y-3">
              <div className="text-xs font-bold text-emerald-400 uppercase tracking-wider flex items-center gap-1.5">
                <CheckCircle2 className="w-4 h-4" /> Transferable Skills ({switchingData?.transferable_skills?.length || 0})
              </div>
              <div className="flex flex-wrap gap-1.5">
                {switchingData?.transferable_skills?.map((sk, idx) => (
                  <span key={idx} className="px-2.5 py-1 rounded-lg text-xs font-semibold bg-emerald-900/60 text-emerald-200 border border-emerald-700/50">
                    ✓ {sk}
                  </span>
                ))}
              </div>
            </div>

            {/* New Skills Needed */}
            <div className="p-5 rounded-xl bg-rose-950/20 border border-rose-900/40 space-y-3">
              <div className="text-xs font-bold text-rose-400 uppercase tracking-wider flex items-center gap-1.5">
                <AlertTriangle className="w-4 h-4" /> New Skills to Acquire ({switchingData?.new_skills_to_learn?.length || 0})
              </div>
              <div className="flex flex-wrap gap-1.5">
                {switchingData?.new_skills_to_learn?.map((sk, idx) => (
                  <span key={idx} className="px-2.5 py-1 rounded-lg text-xs font-semibold bg-rose-900/60 text-rose-200 border border-rose-700/50">
                    + {sk}
                  </span>
                ))}
              </div>
            </div>

          </div>
        </div>
      )}

      {/* Skill Node Detail Modal */}
      {selectedNode && (
        <SkillNodeModal
          node={selectedNode}
          onClose={() => setSelectedNode(null)}
          onUpdateStatus={handleUpdateStatus}
        />
      )}

    </div>
  );
};
