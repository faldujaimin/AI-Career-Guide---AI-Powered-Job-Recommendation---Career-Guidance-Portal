import React from 'react';
import { 
  Sparkles, Cpu, Target, FileText, CheckCircle2, ArrowRight, 
  Map, Code2, Users, Layers, ShieldCheck, Zap 
} from 'lucide-react';

export const LandingPage = ({ onGetStarted, onLogin }) => {
  return (
    <div className="space-y-24 py-8">
      
      {/* Hero Section */}
      <section className="relative text-center max-w-4xl mx-auto px-4 pt-12">
        
        <div className="inline-flex items-center gap-2 px-4 py-1.5 rounded-full bg-blue-950/60 border border-blue-800/60 text-blue-300 text-xs font-semibold uppercase tracking-wider mb-6 animate-pulse">
          <Sparkles className="w-4 h-4 text-blue-400" />
          <span>Next-Generation Career Intelligence System</span>
        </div>

        <h1 className="text-4xl sm:text-6xl font-black text-white tracking-tight leading-tight mb-6">
          Find the Career That <br className="hidden sm:block" />
          <span className="gradient-text">Fits You Perfectly.</span>
        </h1>

        <p className="text-lg sm:text-xl text-slate-300 max-w-2xl mx-auto leading-relaxed mb-8">
          AI-powered job recommendations, explainable match scores, skill-gap analysis, adaptive career roadmaps, and ATS resume optimization.
        </p>

        <div className="flex flex-col sm:flex-row items-center justify-center gap-4">
          <button
            onClick={onGetStarted}
            className="w-full sm:w-auto px-8 py-4 rounded-2xl font-bold text-white bg-gradient-to-r from-blue-600 via-indigo-600 to-purple-600 hover:from-blue-500 hover:to-purple-500 shadow-xl shadow-blue-500/30 flex items-center justify-center gap-2 text-base transition-all"
          >
            <span>Analyze My Profile & Resume</span>
            <ArrowRight className="w-5 h-5" />
          </button>
          
          <button
            onClick={onLogin}
            className="w-full sm:w-auto px-8 py-4 rounded-2xl font-semibold text-slate-300 bg-slate-900 hover:bg-slate-800 border border-slate-800 flex items-center justify-center gap-2 text-base transition-all"
          >
            <span>Explore Career Paths</span>
          </button>
        </div>

        {/* Feature Highlights Grid */}
        <div className="grid grid-cols-2 sm:grid-cols-4 gap-4 mt-16 pt-8 border-t border-slate-900">
          <div className="p-4 rounded-xl bg-slate-900/40 border border-slate-800/80">
            <div className="text-2xl font-black text-blue-400">40%</div>
            <div className="text-xs text-slate-400 font-medium mt-0.5">Skill Match Weight</div>
          </div>
          <div className="p-4 rounded-xl bg-slate-900/40 border border-slate-800/80">
            <div className="text-2xl font-black text-indigo-400">100%</div>
            <div className="text-xs text-slate-400 font-medium mt-0.5">Explainable Scores</div>
          </div>
          <div className="p-4 rounded-xl bg-slate-900/40 border border-slate-800/80">
            <div className="text-2xl font-black text-purple-400">6 Stages</div>
            <div className="text-xs text-slate-400 font-medium mt-0.5">Adaptive Roadmaps</div>
          </div>
          <div className="p-4 rounded-xl bg-slate-900/40 border border-slate-800/80">
            <div className="text-2xl font-black text-emerald-400">Instant</div>
            <div className="text-xs text-slate-400 font-medium mt-0.5">ATS Resume Checker</div>
          </div>
        </div>

      </section>

      {/* Core Intelligence Modules Showcase */}
      <section className="max-w-7xl mx-auto px-4 sm:px-6">
        
        <div className="text-center max-w-2xl mx-auto mb-12">
          <h2 className="text-3xl font-extrabold text-white mb-3">
            An Operating System for Your Career Growth
          </h2>
          <p className="text-sm text-slate-400">
            Beyond basic job search listing — full multi-dimensional AI guidance from resume parsing to interview readiness.
          </p>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
          
          <div className="glass-card p-6 space-y-4">
            <div className="w-12 h-12 rounded-xl bg-blue-600/20 text-blue-400 border border-blue-500/30 flex items-center justify-center">
              <Cpu className="w-6 h-6" />
            </div>
            <h3 className="text-xl font-bold text-white">Explainable Job Matching</h3>
            <p className="text-xs text-slate-400 leading-relaxed">
              Calculates profile-to-job compatibility using technical skills, education, experience, projects, interests, and TF-IDF semantic similarity.
            </p>
            <ul className="space-y-2 text-xs text-slate-300 pt-2">
              <li className="flex items-center gap-2"><CheckCircle2 className="w-4 h-4 text-emerald-400" /> Transparent score breakdowns</li>
              <li className="flex items-center gap-2"><CheckCircle2 className="w-4 h-4 text-emerald-400" /> Explicit missing skills alert</li>
            </ul>
          </div>

          <div className="glass-card p-6 space-y-4">
            <div className="w-12 h-12 rounded-xl bg-indigo-600/20 text-indigo-400 border border-indigo-500/30 flex items-center justify-center">
              <Map className="w-6 h-6" />
            </div>
            <h3 className="text-xl font-bold text-white">Adaptive Career Roadmaps</h3>
            <p className="text-xs text-slate-400 leading-relaxed">
              Identifies your exact skill gaps for a target career goal and generates a step-by-step stage roadmap starting from your current level.
            </p>
            <ul className="space-y-2 text-xs text-slate-300 pt-2">
              <li className="flex items-center gap-2"><CheckCircle2 className="w-4 h-4 text-emerald-400" /> Stage-by-stage node progression</li>
              <li className="flex items-center gap-2"><CheckCircle2 className="w-4 h-4 text-emerald-400" /> Curated learning topic guides</li>
            </ul>
          </div>

          <div className="glass-card p-6 space-y-4">
            <div className="w-12 h-12 rounded-xl bg-purple-600/20 text-purple-400 border border-purple-500/30 flex items-center justify-center">
              <FileText className="w-6 h-6" />
            </div>
            <h3 className="text-xl font-bold text-white">ATS Resume & Bullet Optimizer</h3>
            <p className="text-xs text-slate-400 leading-relaxed">
              Upload your PDF/DOCX resume for automated NLP parsing, ATS keyword density check, and action-oriented bullet point enhancement.
            </p>
            <ul className="space-y-2 text-xs text-slate-300 pt-2">
              <li className="flex items-center gap-2"><CheckCircle2 className="w-4 h-4 text-emerald-400" /> Target role keyword density</li>
              <li className="flex items-center gap-2"><CheckCircle2 className="w-4 h-4 text-emerald-400" /> Action verb & metrics generator</li>
            </ul>
          </div>

        </div>

      </section>

      {/* How it Works Workflow */}
      <section className="max-w-5xl mx-auto px-4 sm:px-6">
        
        <div className="glass-panel p-8 sm:p-12 text-center relative overflow-hidden">
          <h2 className="text-2xl sm:text-3xl font-extrabold text-white mb-8">
            How AI CareerGuide Works
          </h2>

          <div className="grid grid-cols-1 sm:grid-cols-4 gap-6 text-left relative z-10">
            
            <div className="space-y-2">
              <div className="w-8 h-8 rounded-lg bg-blue-600 text-white font-black text-sm flex items-center justify-center">1</div>
              <h4 className="font-bold text-white text-sm">Create Profile</h4>
              <p className="text-xs text-slate-400">Enter degree, skills, projects, and target career goal.</p>
            </div>

            <div className="space-y-2">
              <div className="w-8 h-8 rounded-lg bg-indigo-600 text-white font-black text-sm flex items-center justify-center">2</div>
              <h4 className="font-bold text-white text-sm">Upload Resume</h4>
              <p className="text-xs text-slate-400">AI parses PDF/DOCX resume & normalizes skill taxonomy.</p>
            </div>

            <div className="space-y-2">
              <div className="w-8 h-8 rounded-lg bg-purple-600 text-white font-black text-sm flex items-center justify-center">3</div>
              <h4 className="font-bold text-white text-sm">AI Analyzes Gap</h4>
              <p className="text-xs text-slate-400">Generates match score & adaptive step-by-step roadmap.</p>
            </div>

            <div className="space-y-2">
              <div className="w-8 h-8 rounded-lg bg-emerald-600 text-white font-black text-sm flex items-center justify-center">4</div>
              <h4 className="font-bold text-white text-sm">Apply & Excel</h4>
              <p className="text-xs text-slate-400">Practice mock interviews and land your target role.</p>
            </div>

          </div>

          <div className="mt-10 pt-6 border-t border-slate-800">
            <button
              onClick={onGetStarted}
              className="px-6 py-3 rounded-xl font-bold bg-blue-600 hover:bg-blue-500 text-white transition-all shadow-lg shadow-blue-600/30 text-sm"
            >
              Get Started Now — Free
            </button>
          </div>

        </div>

      </section>

    </div>
  );
};
