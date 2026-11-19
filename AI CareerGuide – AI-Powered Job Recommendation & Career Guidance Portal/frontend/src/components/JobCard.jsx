import React from 'react';
import { Building2, MapPin, DollarSign, Sparkles, Bookmark, ArrowUpRight, CheckCircle2 } from 'lucide-react';

export const JobCard = ({ job, onInspect, onSave, onApply, isSaved, isApplied }) => {
  const matchScore = job.overall_match || 80.0;
  
  // Dynamic score color badge
  const getScoreColor = (score) => {
    if (score >= 85) return 'bg-emerald-950/80 text-emerald-300 border-emerald-800/80';
    if (score >= 70) return 'bg-blue-950/80 text-blue-300 border-blue-800/80';
    return 'bg-amber-950/80 text-amber-300 border-amber-800/80';
  };

  return (
    <div className="glass-card p-5 flex flex-col justify-between group hover:shadow-xl hover:shadow-blue-500/5 transition-all">
      <div>
        
        {/* Top bar: Company & Score */}
        <div className="flex items-start justify-between gap-3 mb-3">
          <div className="flex items-center gap-3">
            <div className="w-10 h-10 rounded-xl bg-slate-800 border border-slate-700 flex items-center justify-center font-bold text-blue-400 shrink-0">
              {job.company_name ? job.company_name.charAt(0) : 'T'}
            </div>
            <div>
              <h3 className="font-bold text-base text-white group-hover:text-blue-400 transition-colors line-clamp-1">
                {job.title}
              </h3>
              <p className="text-xs text-slate-400 font-medium flex items-center gap-1">
                <Building2 className="w-3.5 h-3.5 text-slate-500" /> {job.company_name}
              </p>
            </div>
          </div>

          <div className={`px-2.5 py-1 rounded-lg border text-xs font-black flex items-center gap-1 shrink-0 ${getScoreColor(matchScore)}`}>
            <Sparkles className="w-3.5 h-3.5" />
            <span>{matchScore}% Match</span>
          </div>
        </div>

        {/* Location & Meta */}
        <div className="flex flex-wrap items-center gap-2 text-xs text-slate-300 mb-4">
          <span className="px-2.5 py-1 rounded-md bg-slate-950 border border-slate-800 flex items-center gap-1">
            <MapPin className="w-3 h-3 text-slate-400" /> {job.location} ({job.work_mode})
          </span>
          {job.salary_max > 0 ? (
            <span className="px-2.5 py-1 rounded-md bg-slate-950 border border-slate-800 flex items-center gap-1 text-emerald-400 font-semibold">
              <DollarSign className="w-3 h-3" /> ${(job.salary_min / 1000).toFixed(0)}k - ${(job.salary_max / 1000).toFixed(0)}k
            </span>
          ) : null}
          <span className="px-2.5 py-1 rounded-md bg-slate-950 border border-slate-800 text-slate-400">
            {job.min_experience === 0 ? 'Fresher (0 yrs)' : `${job.min_experience}+ yrs exp`}
          </span>
        </div>

        {/* Required Skills Badges */}
        <div className="space-y-1.5 mb-4">
          <div className="text-[11px] font-semibold text-slate-400 uppercase tracking-wider">Required Tech Stack</div>
          <div className="flex flex-wrap gap-1.5">
            {job.required_skills && job.required_skills.slice(0, 5).map((sk, idx) => (
              <span 
                key={idx}
                className="px-2 py-0.5 rounded text-[11px] font-medium bg-slate-800/80 text-slate-300 border border-slate-700/60"
              >
                {sk}
              </span>
            ))}
          </div>
        </div>

      </div>

      {/* Footer Buttons */}
      <div className="pt-3 border-t border-slate-800/80 flex items-center justify-between gap-2">
        <button
          onClick={() => onInspect(job)}
          className="text-xs font-semibold text-blue-400 hover:text-blue-300 flex items-center gap-1 transition-colors"
        >
          <span>Why this match?</span>
          <ArrowUpRight className="w-3.5 h-3.5" />
        </button>

        <div className="flex items-center gap-2">
          <button
            onClick={() => onSave(job.id)}
            title={isSaved ? 'Saved' : 'Save job'}
            className={`p-2 rounded-lg border transition-all ${
              isSaved 
                ? 'bg-amber-950/60 text-amber-400 border-amber-800' 
                : 'bg-slate-950 text-slate-400 border-slate-800 hover:text-white hover:border-slate-700'
            }`}
          >
            <Bookmark className="w-4 h-4" />
          </button>

          <button
            onClick={() => onApply(job.id)}
            disabled={isApplied}
            className={`px-3.5 py-1.5 rounded-lg text-xs font-semibold text-white transition-all ${
              isApplied 
                ? 'bg-slate-800 text-slate-400 cursor-not-allowed border border-slate-700' 
                : 'bg-blue-600 hover:bg-blue-500 shadow-md shadow-blue-600/25'
            }`}
          >
            {isApplied ? 'Applied ✓' : 'Apply'}
          </button>
        </div>
      </div>
    </div>
  );
};
