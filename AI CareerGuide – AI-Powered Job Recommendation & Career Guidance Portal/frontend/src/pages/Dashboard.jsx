import React, { useState, useEffect } from 'react';
import api from '../services/api';
import { JobCard } from '../components/JobCard';
import { ExplainabilityModal } from '../components/ExplainabilityModal';
import { CareerGoalModal } from '../components/CareerGoalModal';
import { 
  Compass, Sparkles, Target, Award, BookOpen, ArrowRight, 
  Briefcase, CheckCircle2, TrendingUp, AlertCircle, FileText, Upload
} from 'lucide-react';
import { ResponsiveContainer, RadarChart, PolarGrid, PolarAngleAxis, PolarRadiusAxis, Radar } from 'recharts';

export const Dashboard = ({ setActiveTab }) => {
  const [data, setData] = useState(null);
  const [loading, setLoading] = useState(true);
  const [selectedJob, setSelectedJob] = useState(null);
  const [savedJobs, setSavedJobs] = useState([]);
  const [appliedJobs, setAppliedJobs] = useState([]);
  const [showGoalModal, setShowGoalModal] = useState(false);

  useEffect(() => {
    fetchDashboard();
  }, []);

  const fetchDashboard = async () => {
    try {
      const res = await api.get('/recommendations/dashboard');
      setData(res.data);
    } catch (err) {
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  const handleSave = async (jobId) => {
    try {
      const res = await api.post(`/jobs/${jobId}/save`);
      if (res.data.saved) {
        setSavedJobs((prev) => [...prev, jobId]);
      } else {
        setSavedJobs((prev) => prev.filter((id) => id !== jobId));
      }
    } catch (err) {
      console.error(err);
    }
  };

  const handleApply = async (jobId) => {
    try {
      await api.post(`/jobs/${jobId}/apply`);
      setAppliedJobs((prev) => [...prev, jobId]);
    } catch (err) {
      console.error(err);
    }
  };

  if (loading) {
    return (
      <div className="flex flex-col items-center justify-center min-h-[60vh] space-y-4">
        <div className="w-10 h-10 border-4 border-blue-500 border-t-transparent rounded-full animate-spin"></div>
        <p className="text-sm font-semibold text-slate-400">Computing AI career recommendations...</p>
      </div>
    );
  }

  const jobs = data?.recommended_jobs || [];
  const readiness = data?.job_readiness || 75.0;

  // Radar chart metrics data
  const radarData = [
    { subject: 'Skills', A: Math.min(100, (data?.total_skills_count || 5) * 16), fullMark: 100 },
    { subject: 'Projects', A: 75, fullMark: 100 },
    { subject: 'Resume ATS', A: 82, fullMark: 100 },
    { subject: 'Experience', A: 60, fullMark: 100 },
    { subject: 'Interviews', A: 70, fullMark: 100 },
  ];

  return (
    <div className="space-y-8 pb-12">
      
      {/* Top Banner: Hello & Readiness Gauge */}
      <div className="glass-panel p-6 sm:p-8 bg-gradient-to-r from-slate-900 via-blue-950/40 to-slate-900 border border-slate-800 flex flex-col md:flex-row items-center justify-between gap-6">
        
        <div className="space-y-3 text-center md:text-left">
          <div className="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-blue-950/80 border border-blue-800/60 text-blue-300 text-xs font-semibold uppercase">
            <Sparkles className="w-3.5 h-3.5 text-blue-400" /> AI Career Dashboard
          </div>
          <h1 className="text-3xl sm:text-4xl font-black text-white">
            Hello, {data?.user_name || 'Candidate'} 👋
          </h1>
          <p className="text-sm text-slate-300 max-w-xl">
            Target Goal: <span className="font-bold text-blue-400">{data?.target_role || 'Software Developer'}</span> • Based on your current profile, skills, and projects portfolio.
          </p>

          <div className="flex flex-wrap gap-2 pt-2 justify-center md:justify-start">
            <button
              onClick={() => setShowGoalModal(true)}
              className="px-4 py-2 rounded-xl text-xs font-bold bg-blue-600 hover:bg-blue-500 text-white transition-all shadow-md shadow-blue-600/20 flex items-center gap-1.5"
            >
              <Target className="w-3.5 h-3.5" /> Update Career Goal
            </button>

            <button
              onClick={() => setActiveTab('resume')}
              className="px-4 py-2 rounded-xl text-xs font-bold bg-gradient-to-r from-purple-600 to-indigo-600 hover:from-purple-500 hover:to-indigo-500 text-white transition-all shadow-md shadow-purple-600/20 flex items-center gap-1.5"
            >
              <Upload className="w-3.5 h-3.5" /> Upload Resume / CV
            </button>

            <button
              onClick={() => setActiveTab('roadmap')}
              className="px-4 py-2 rounded-xl text-xs font-bold bg-slate-800 hover:bg-slate-700 text-slate-200 border border-slate-700 transition-all flex items-center gap-1.5"
            >
              <BookOpen className="w-3.5 h-3.5 text-indigo-400" /> View Skill Roadmap
            </button>
          </div>
        </div>

        {/* Readiness Gauge */}
        <div className="flex items-center gap-4 bg-slate-950/60 p-4 rounded-2xl border border-slate-800 shrink-0">
          <div className="relative w-24 h-24 flex items-center justify-center">
            <svg className="w-full h-full transform -rotate-90" viewBox="0 0 36 36">
              <path
                className="text-slate-800"
                strokeWidth="3.5"
                stroke="currentColor"
                fill="none"
                d="M18 2.0845 a 15.9155 15.9155 0 0 1 0 31.831 a 15.9155 15.9155 0 0 1 0 -31.831"
              />
              <path
                className="text-blue-500 transition-all duration-1000"
                strokeDasharray={`${readiness}, 100`}
                strokeWidth="3.5"
                strokeLinecap="round"
                stroke="currentColor"
                fill="none"
                d="M18 2.0845 a 15.9155 15.9155 0 0 1 0 31.831 a 15.9155 15.9155 0 0 1 0 -31.831"
              />
            </svg>
            <div className="absolute flex flex-col items-center">
              <span className="text-xl font-black text-white">{readiness}%</span>
              <span className="text-[9px] uppercase font-bold text-slate-400">Readiness</span>
            </div>
          </div>

          <div className="space-y-1">
            <div className="text-xs font-bold uppercase tracking-wider text-slate-400">Job Readiness</div>
            <div className="text-sm font-extrabold text-white">
              {readiness >= 80 ? 'High Readiness' : 'Moderate Readiness'}
            </div>
            <div className="text-[11px] text-slate-400">
              Profile completion: <span className="text-emerald-400 font-bold">{data?.profile_completion}%</span>
            </div>
          </div>
        </div>

      </div>

      {/* Metrics Row */}
      <div className="grid grid-cols-2 lg:grid-cols-4 gap-4">
        
        <div className="glass-card p-4 space-y-1">
          <div className="text-xs font-medium text-slate-400">Technical Skills</div>
          <div className="text-2xl font-black text-white">{data?.total_skills_count || 0} Skills</div>
          <div className="text-[11px] text-blue-400 font-semibold">Normalized in taxonomy</div>
        </div>

        <div className="glass-card p-4 space-y-1">
          <div className="text-xs font-medium text-slate-400">Recommended Jobs</div>
          <div className="text-2xl font-black text-white">{jobs.length} Available</div>
          <div className="text-[11px] text-emerald-400 font-semibold">Ordered by match score</div>
        </div>

        <div className="glass-card p-4 space-y-1">
          <div className="text-xs font-medium text-slate-400">Top Match Compatibility</div>
          <div className="text-2xl font-black text-white">{jobs[0]?.overall_match || 88}%</div>
          <div className="text-[11px] text-indigo-400 font-semibold">{jobs[0]?.title || 'Software Developer'}</div>
        </div>

        <div 
          onClick={() => setActiveTab('resume')}
          className="glass-card p-4 space-y-1 cursor-pointer hover:border-purple-500/50 transition-all group"
        >
          <div className="text-xs font-medium text-slate-400 flex items-center justify-between">
            <span>ATS Resume Benchmark</span>
            <Upload className="w-3.5 h-3.5 text-purple-400 group-hover:scale-110 transition-transform" />
          </div>
          <div className="text-2xl font-black text-white">82 / 100</div>
          <div className="text-[11px] text-purple-400 font-semibold flex items-center gap-1">
            <span>Click to upload / scan CV</span> <ArrowRight className="w-3 h-3" />
          </div>
        </div>

      </div>

      {/* Main Grid: Recommended Jobs & Skill Radar Analytics */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
        
        {/* Recommended Jobs Column (2 Cols) */}
        <div className="lg:col-span-2 space-y-4">
          <div className="flex items-center justify-between">
            <div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <Briefcase className="w-5 h-5 text-blue-400" /> Recommended Job Opportunities
              </h2>
              <p className="text-xs text-slate-400">AI-ranked jobs based on your technical skills, degree, and projects</p>
            </div>

            <button
              onClick={() => setActiveTab('jobs')}
              className="text-xs font-bold text-blue-400 hover:text-blue-300 flex items-center gap-1"
            >
              View All <ArrowRight className="w-3.5 h-3.5" />
            </button>
          </div>

          <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
            {jobs.slice(0, 4).map((job) => (
              <JobCard
                key={job.id}
                job={job}
                onInspect={(j) => setSelectedJob(j)}
                onSave={handleSave}
                onApply={handleApply}
                isSaved={savedJobs.includes(job.id)}
                isApplied={appliedJobs.includes(job.id)}
              />
            ))}
          </div>
        </div>

        {/* Career Intelligence Radar Chart */}
        <div className="glass-panel p-6 space-y-4 flex flex-col justify-between">
          <div>
            <h3 className="text-base font-bold text-white mb-1">Career Intelligence Radar</h3>
            <p className="text-xs text-slate-400">Multi-dimensional capability assessment</p>
            
            <div className="h-64 w-full my-2">
              <ResponsiveContainer width="100%" height="100%">
                <RadarChart cx="50%" cy="50%" outerRadius="75%" data={radarData}>
                  <PolarGrid stroke="#334155" />
                  <PolarAngleAxis dataKey="subject" stroke="#94a3b8" tick={{ fontSize: 11 }} />
                  <PolarRadiusAxis angle={30} domain={[0, 100]} stroke="#475569" />
                  <Radar name="Candidate Profile" dataKey="A" stroke="#3b82f6" fill="#3b82f6" fillOpacity={0.4} />
                </RadarChart>
              </ResponsiveContainer>
            </div>
          </div>

          <div className="p-3 rounded-xl bg-slate-950/60 border border-slate-800 space-y-1.5">
            <div className="text-xs font-bold text-slate-300 flex items-center gap-1.5">
              <TrendingUp className="w-4 h-4 text-emerald-400" /> Career Insight Tip
            </div>
            <p className="text-[11px] text-slate-400 leading-relaxed">
              Adding 1 containerization skill (Docker) and 1 cloud deployment project will boost your job compatibility score by ~12%!
            </p>
          </div>
        </div>

      </div>

      {/* Explainability Breakdown Modal */}
      {selectedJob && (
        <ExplainabilityModal
          job={selectedJob}
          onClose={() => setSelectedJob(null)}
          onApply={handleApply}
          isApplied={appliedJobs.includes(selectedJob.id)}
        />
      )}

      {/* Target Career Goal Update Modal */}
      {showGoalModal && (
        <CareerGoalModal
          currentRole={data?.target_role}
          onClose={() => setShowGoalModal(false)}
          onSave={() => fetchDashboard()}
        />
      )}

    </div>
  );
};
