import React, { useState, useEffect } from 'react';
import api from '../services/api';
import { Code2, Sparkles, CheckCircle2, Layers, Award, ArrowUpRight, ArrowLeft } from 'lucide-react';

export const ProjectsPage = ({ setActiveTab }) => {
  const [data, setData] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchProjects();
  }, []);

  const fetchProjects = async () => {
    try {
      const res = await api.get('/projects/recommendations');
      setData(res.data);
    } catch (err) {
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  if (loading) return <div className="text-center py-12 text-slate-400">Loading project recommendations...</div>;

  const projects = data?.recommended_projects || [];

  return (
    <div className="space-y-8 pb-12 max-w-5xl mx-auto">

      {/* Back Button */}
      <button
        onClick={() => setActiveTab('dashboard')}
        className="inline-flex items-center gap-2 px-4 py-2 rounded-xl text-xs font-bold text-slate-300 hover:text-white bg-slate-900 hover:bg-slate-800 border border-slate-800 hover:border-slate-700 transition-all group"
      >
        <ArrowLeft className="w-3.5 h-3.5 group-hover:-translate-x-0.5 transition-transform" />
        Back to Dashboard
      </button>
      
      {/* Header */}
      <div className="glass-panel p-6 space-y-2">
        <div className="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-blue-950/80 border border-blue-800/60 text-blue-300 text-xs font-semibold uppercase">
          <Sparkles className="w-3.5 h-3.5 text-blue-400" /> Portfolio Building
        </div>
        <h1 className="text-3xl font-black text-white">Recommended Projects for {data?.target_role}</h1>
        <p className="text-xs text-slate-400">Build these high-impact projects to demonstrate practical domain expertise to recruiters</p>
      </div>

      {/* Projects Grid */}
      <div className="space-y-6">
        {projects.map(proj => (
          <div key={proj.id} className="glass-panel p-6 space-y-4 hover:border-slate-700 transition-all">
            
            <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-2">
              <div>
                <span className="px-2.5 py-0.5 rounded text-[10px] font-bold uppercase tracking-wider bg-indigo-950 text-indigo-300 border border-indigo-800">
                  Difficulty: {proj.difficulty}
                </span>
                <h3 className="text-xl font-bold text-white mt-1">{proj.title}</h3>
              </div>

              <div className="px-3 py-1 rounded-lg bg-emerald-950/80 text-emerald-300 border border-emerald-800 text-xs font-semibold shrink-0">
                {proj.portfolio_value}
              </div>
            </div>

            {/* Tech Stack */}
            <div className="space-y-1.5">
              <div className="text-[11px] font-bold text-slate-400 uppercase tracking-wider">Required Technologies</div>
              <div className="flex flex-wrap gap-1.5">
                {proj.technologies.map((tech, idx) => (
                  <span key={idx} className="px-2.5 py-1 rounded-md text-xs font-medium bg-slate-800 text-slate-200 border border-slate-700">
                    {tech}
                  </span>
                ))}
              </div>
            </div>

            {/* Feature Checklist */}
            <div className="grid grid-cols-1 sm:grid-cols-2 gap-4 pt-2 border-t border-slate-800">
              <div className="space-y-1.5">
                <div className="text-xs font-bold text-slate-300">Expected Learning Outcome</div>
                <p className="text-xs text-slate-400 leading-relaxed">{proj.expected_learning}</p>
              </div>

              <div className="space-y-1.5">
                <div className="text-xs font-bold text-slate-300">Suggested Key Features</div>
                <ul className="space-y-1 text-xs text-slate-400">
                  {proj.suggested_features.map((feat, idx) => (
                    <li key={idx} className="flex items-center gap-1.5">
                      <CheckCircle2 className="w-3.5 h-3.5 text-blue-400" />
                      <span>{feat}</span>
                    </li>
                  ))}
                </ul>
              </div>
            </div>

          </div>
        ))}
      </div>

    </div>
  );
};
