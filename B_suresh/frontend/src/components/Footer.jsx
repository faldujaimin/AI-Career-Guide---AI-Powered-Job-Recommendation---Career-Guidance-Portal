import React from 'react';
import { Cpu, ShieldCheck } from 'lucide-react';

export const Footer = () => {
  return (
    <footer className="border-t border-slate-900 bg-slate-950/60 py-8 px-4 mt-auto">
      <div className="max-w-7xl mx-auto flex flex-col sm:flex-row items-center justify-between gap-4 text-xs text-slate-400">
        
        <div className="flex items-center gap-2">
          <div className="w-6 h-6 rounded-lg bg-blue-600 flex items-center justify-center text-white">
            <Cpu className="w-3.5 h-3.5" />
          </div>
          <span className="font-bold text-white">AI CareerGuide Platform</span>
          <span>© 2026</span>
        </div>

        <div className="flex items-center gap-4">
          <span className="flex items-center gap-1 text-slate-400">
            <ShieldCheck className="w-3.5 h-3.5 text-blue-400" /> Explainable ML Recommendation Engine
          </span>
          <span className="text-slate-400">• FastAPI + React + Scikit-Learn</span>
        </div>

      </div>
    </footer>
  );
};
