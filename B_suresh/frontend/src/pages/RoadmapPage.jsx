import React, { useState, useEffect } from 'react';
import api from '../services/api';
import { 
  Map, CheckCircle2, Circle, Sparkles, BookOpen, 
  Layers, ArrowDown, ArrowLeft, RefreshCw, Network, Upload, ArrowRight, Briefcase, ShieldCheck, Zap
} from 'lucide-react';

export const RoadmapPage = ({ setActiveTab }) => {
  // Resume upload & analysis state
  const [uploading, setUploading] = useState(false);
  const [selectedFile, setSelectedFile] = useState(null);
  const [resumeData, setResumeData] = useState(null);
  const [syncMsg, setSyncMsg] = useState('');
  const [syncing, setSyncing] = useState(false);

  const [roadmap, setRoadmap] = useState(null);
  const [loading, setLoading] = useState(true);
  const [selectedRole, setSelectedRole] = useState('Software Developer');
  // selectedRole can be overridden after resume analysis if target role detected

  const seedRoles = [
    "Software Developer", "Backend Developer", "Frontend Developer", "Full Stack Developer",
    "Python Developer", "Java Developer", "Machine Learning Engineer", "Data Scientist",
    "Data Analyst", "AI Engineer", "DevOps Engineer", "Cloud Engineer"
  ];

  useEffect(() => {
    fetchRoadmap(selectedRole);
  }, [selectedRole]);

  // Upload handlers
  const handleFileChange = (e) => {
    setSelectedFile(e.target.files[0]);
  };

  const handleResumeUpload = async (e) => {
    e.preventDefault();
    if (!selectedFile) return;
    setUploading(true);
    const formData = new FormData();
    formData.append('file', selectedFile);
    try {
      const res = await api.post('/resume/upload', formData, {
        headers: { 'Content-Type': 'multipart/form-data' }
      });
      setResumeData(res.data);
      // optionally set role based on parsed profile if provided
      if (res.data.parsed_profile && res.data.parsed_profile.target_role) {
        setSelectedRole(res.data.parsed_profile.target_role);
      }
    } catch (err) {
      alert('Failed to upload and analyze resume.');
    } finally {
      setUploading(false);
    }
  };

  const handleSyncSkills = async () => {
    setSyncing(true);
    setSyncMsg('');
    try {
      const payload = { skills: resumeData?.parsed_profile?.skills || [] };
      const res = await api.post('/resume/sync-skills', payload);
      setSyncMsg(res.data.message || 'Skills synced');
    } catch (err) {
      setSyncMsg(err.response?.data?.detail || 'Sync failed');
    } finally {
      setSyncing(false);
    }
  };

  const fetchRoadmap = async (role) => {
    setLoading(true);
    try {
      const res = await api.get(`/skills/roadmap?target_role=${encodeURIComponent(role)}`);
      setRoadmap(res.data);
    } catch (err) {
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  const stages = roadmap?.stages || [];
  const progress = roadmap?.overall_progress || 0;

  return (
    <div className="space-y-8 pb-12 max-w-5xl mx-auto">
      
      {/* Back Button & Navigation Bar */}
      <div className="flex items-center justify-between">
        <button
          onClick={() => setActiveTab('dashboard')}
          className="inline-flex items-center gap-2 px-4 py-2 rounded-xl text-xs font-bold text-slate-300 hover:text-white bg-slate-900 hover:bg-slate-800 border border-slate-800 hover:border-slate-700 transition-all group"
        >
          <ArrowLeft className="w-3.5 h-3.5 group-hover:-translate-x-0.5 transition-transform" />
          Back to Dashboard
        </button>

        <button
          onClick={() => setActiveTab('skillmap')}
          className="inline-flex items-center gap-2 px-4 py-2 rounded-xl text-xs font-bold text-blue-400 hover:text-white bg-blue-950/60 hover:bg-blue-900/60 border border-blue-800/80 transition-all"
        >
          <Network className="w-3.5 h-3.5" /> Switch to AI Skill Graph View
        </button>
      </div>

      {/* Top Banner */}
      <div className="glass-panel p-6 sm:p-8 space-y-6 bg-gradient-to-r from-slate-950 via-indigo-950/20 to-slate-950 border border-indigo-900/40">
          {/* Resume Upload Section */}
          <div className="mb-4 p-4 bg-slate-900/60 rounded-xl border border-slate-800">
            <h3 className="text-lg font-bold text-white mb-2">Upload & Analyze Your Resume / CV</h3>
            <form onSubmit={handleResumeUpload} className="flex items-center gap-2">
              <input
                type="file"
                accept=".pdf,.docx,.doc,.txt"
                onChange={handleFileChange}
                className="text-xs text-slate-300 file:mr-4 file:py-2.5 file:px-4 file:rounded-xl file:border-0 file:text-xs file:font-semibold file:bg-purple-600 file:text-white hover:file:bg-purple-500 cursor-pointer"
              />
              <button
                type="submit"
                disabled={!selectedFile || uploading}
                className="px-4 py-2 rounded-xl bg-purple-600 hover:bg-purple-500 text-white disabled:opacity-50"
              >
                {uploading ? <RefreshCw className="w-4 h-4 animate-spin inline" /> : <Upload className="w-4 h-4 inline" />}
                {uploading ? 'Analyzing...' : 'Upload & Analyze'}
              </button>
            </form>
            {resumeData && (
              <div className="mt-2 flex items-center gap-2">
                <button
                  onClick={handleSyncSkills}
                  disabled={syncing}
                  className="px-3 py-1 rounded-xl bg-indigo-600 hover:bg-indigo-500 text-white text-xs disabled:opacity-50"
                >
                  {syncing ? 'Syncing...' : 'Sync Skills to Profile'}
                </button>
                {syncMsg && <span className="text-xs text-green-400">{syncMsg}</span>}
              </div>
            )}
          </div>
        <div className="flex flex-col md:flex-row md:items-center justify-between gap-4">
          <div>
            <div className="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-indigo-950/80 border border-indigo-800/60 text-indigo-300 text-xs font-semibold uppercase mb-2">
              <Sparkles className="w-3.5 h-3.5 text-indigo-400" /> Adaptive Career Learning Path
            </div>
            <h1 className="text-3xl font-black text-white">{roadmap?.target_role || selectedRole} Roadmap</h1>
            <p className="text-xs text-slate-400 mt-1">
              Step-by-step curriculum stages tailored to your current acquired skills ({roadmap?.user_skills?.join(', ') || 'Python, SQL'})
            </p>
          </div>

          {/* Role Selector & Progress */}
          <div className="flex flex-col sm:flex-row items-center gap-4 shrink-0">
            <div className="w-full sm:w-60">
              <label className="block text-[10px] font-bold uppercase tracking-wider text-slate-400 mb-1">Target Career Role</label>
              <select
                value={selectedRole}
                onChange={(e) => setSelectedRole(e.target.value)}
                className="w-full bg-slate-950 text-white font-bold text-xs p-2.5 rounded-xl border border-slate-800 focus:outline-none focus:border-indigo-500"
              >
                {seedRoles.map(r => (
                  <option key={r} value={r}>{r}</option>
                ))}
              </select>
            </div>

            <div className="w-full sm:w-48 bg-slate-950 p-3 rounded-xl border border-slate-800 space-y-1.5">
              <div className="flex justify-between text-xs font-bold">
                <span className="text-slate-300">Completion</span>
                <span className="text-indigo-400">{progress}%</span>
              </div>
              <div className="w-full h-2 bg-slate-800 rounded-full overflow-hidden">
                <div className="h-full bg-gradient-to-r from-blue-500 to-indigo-500 rounded-full transition-all duration-700" style={{ width: `${progress}%` }}></div>
              </div>
            </div>
          </div>
        </div>
      </div>

      {/* Stage Nodes Diagram */}
      {(loading || uploading) ? (
        <div className="text-center py-12 text-slate-400 flex flex-col items-center gap-2">
          <RefreshCw className="w-6 h-6 animate-spin text-indigo-400" />
          <span>Generating personalized roadmap curriculum...</span>
        </div>
      ) : (
        <div className="space-y-6">
          {resumeData && resumeData.recommended_jobs && resumeData.recommended_jobs.length > 0 && (
                <div className="mt-6">
                  <h3 className="text-xl font-bold text-white mb-3">Job Recommendations from Your Resume</h3>
                  <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                    {resumeData.recommended_jobs.map((job) => {
                      const isApplied = false; // placeholder, integration with apply endpoint can be added later
                      return (
                        <div key={job.id} className="p-4 rounded-xl bg-slate-950 border border-slate-800 hover:border-blue-500/50 transition-all flex flex-col justify-between">
                          <div className="space-y-2">
                            <h4 className="font-bold text-white">{job.title}</h4>
                            <p className="text-xs text-slate-400">{job.company_name} • {job.location} ({job.work_mode})</p>
                            <p className="text-xs text-emerald-300">Match: {job.overall_match}%</p>
                          </div>
                          <button className="mt-2 px-3 py-1 rounded-md bg-blue-600 hover:bg-blue-500 text-white text-xs">
                            View Details
                          </button>
                        </div>
                      );
                    })}
                  </div>
                </div>
              )}
              {stages.map((stg, idx) => (
            <React.Fragment key={stg.stage}>
              <div className={`glass-panel p-6 border transition-all ${
                stg.status === 'Completed'
                  ? 'border-emerald-800/60 bg-emerald-950/10'
                  : stg.status === 'In Progress'
                  ? 'border-indigo-700/80 bg-indigo-950/20 shadow-lg shadow-indigo-500/5'
                  : 'border-slate-800 bg-slate-900/40 opacity-80'
              }`}>
                
                <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-4 mb-4">
                  <div className="flex items-center gap-3">
                    <div className={`w-10 h-10 rounded-xl font-black text-sm flex items-center justify-center shrink-0 ${
                      stg.status === 'Completed'
                        ? 'bg-emerald-600 text-white'
                        : stg.status === 'In Progress'
                        ? 'bg-indigo-600 text-white ring-4 ring-indigo-500/20'
                        : 'bg-slate-800 text-slate-400'
                    }`}>
                      {stg.stage}
                    </div>
                    <div>
                      <h3 className="text-lg font-bold text-white">{stg.title}</h3>
                      <div className="flex items-center gap-2 text-xs">
                        <span className={`font-semibold ${
                          stg.status === 'Completed' ? 'text-emerald-400' : stg.status === 'In Progress' ? 'text-indigo-400' : 'text-slate-400'
                        }`}>
                          Status: {stg.status}
                        </span>
                      </div>
                    </div>
                  </div>

                  <div className="flex flex-wrap gap-1.5">
                    {stg.skills.map((sk, skIdx) => {
                      const isDone = stg.completed_skills.includes(sk);
                      return (
                        <span
                          key={skIdx}
                          className={`px-2.5 py-1 rounded-lg text-xs font-semibold border flex items-center gap-1 ${
                            isDone
                              ? 'bg-emerald-950/80 text-emerald-300 border-emerald-800/80'
                              : 'bg-slate-950 text-slate-400 border-slate-800'
                          }`}
                        >
                          {isDone ? <CheckCircle2 className="w-3.5 h-3.5 text-emerald-400" /> : <Circle className="w-3.5 h-3.5 text-slate-500" />}
                          <span>{sk}</span>
                        </span>
                      );
                    })}
                  </div>
                </div>

                {/* Topics Checklist */}
                <div className="pt-4 border-t border-slate-800/80 space-y-2">
                  <div className="text-[11px] font-bold text-slate-400 uppercase tracking-wider flex items-center gap-1.5">
                    <BookOpen className="w-3.5 h-3.5 text-indigo-400" /> Key Learning Curriculum Topics
                  </div>
                  <div className="grid grid-cols-1 sm:grid-cols-3 gap-2">
                    {stg.topics.map((t, tIdx) => (
                      <div key={tIdx} className="p-2.5 rounded-lg bg-slate-950/60 border border-slate-800 text-xs text-slate-300">
                        • {t}
                      </div>
                    ))}
                  </div>
                </div>

              </div>

              {/* Connecting Arrow */}
              {idx < stages.length - 1 && (
                <div className="flex justify-center my-2">
                  <div className="w-8 h-8 rounded-full bg-slate-900 border border-slate-800 flex items-center justify-center text-slate-500">
                    <ArrowDown className="w-4 h-4 text-indigo-400" />
                  </div>
                </div>
              )}
            </React.Fragment>
          ))}
        </div>
      )}

    </div>
  );
};
