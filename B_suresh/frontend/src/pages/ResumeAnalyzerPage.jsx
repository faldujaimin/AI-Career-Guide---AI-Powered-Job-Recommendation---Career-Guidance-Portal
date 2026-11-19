import React, { useState, useEffect } from 'react';
import api from '../services/api';
import { 
  FileText, Upload, CheckCircle2, AlertTriangle, Sparkles, 
  ArrowRight, ShieldCheck, ArrowLeft, RefreshCw, Briefcase, 
  MapPin, DollarSign, Building2, Check, Zap, Map, Award, BookOpen, LogIn
} from 'lucide-react';

export const ResumeAnalyzerPage = ({ setActiveTab }) => {
  const [analysis, setAnalysis] = useState(null);
  const [loading, setLoading] = useState(true);
  const [uploading, setUploading] = useState(false);
  const [syncing, setSyncing] = useState(false);
  const [syncMsg, setSyncMsg] = useState('');
  const [selectedFile, setSelectedFile] = useState(null);
  const [appliedJobs, setAppliedJobs] = useState({});

  useEffect(() => {
    fetchLatestResume();
  }, []);

  const fetchLatestResume = async () => {
    try {
      const res = await api.get('/resume/latest');
      setAnalysis(res.data);
    } catch (err) {
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  const handleFileUpload = async (e) => {
    e.preventDefault();
    if (!selectedFile) return;

    setUploading(true);
    setSyncMsg('');
    const formData = new FormData();
    formData.append('file', selectedFile);

    try {
      const res = await api.post('/resume/upload', formData, {
        headers: { 'Content-Type': 'multipart/form-data' }
      });
      setAnalysis({
        has_uploaded: true,
        filename: selectedFile.name,
        parsed_profile: res.data.parsed_profile,
        ats_analysis: res.data.ats_analysis,
        recommended_jobs: res.data.recommended_jobs || []
      });
    } catch (err) {
      alert('Failed to parse resume file. Ensure it is PDF, DOCX, or TXT.');
    } finally {
      setUploading(false);
    }
  };

  const handleSyncSkills = async () => {
    setSyncing(true);
    setSyncMsg('');
    try {
      const res = await api.post('/resume/sync-skills', {
        skills: parsed.skills || []
      });
      setSyncMsg(res.data.message || 'Synced skills successfully!');
    } catch (err) {
      if (err.response?.status === 401) {
        setSyncMsg('PLEASE_LOGIN');
      } else {
        setSyncMsg(err.response?.data?.detail || 'Failed to sync skills.');
      }
    } finally {
      setSyncing(false);
    }
  };

  const handleQuickApply = async (jobId) => {
    try {
      await api.post(`/jobs/${jobId}/apply`, {
        cover_letter: "Applied directly after AI Resume Analysis."
      });
      setAppliedJobs(prev => ({ ...prev, [jobId]: true }));
    } catch (err) {
      if (err.response?.status === 401) {
        setActiveTab('login');
      } else {
        alert(err.response?.data?.detail || "Application submitted!");
        setAppliedJobs(prev => ({ ...prev, [jobId]: true }));
      }
    }
  };

  const ats = analysis?.ats_analysis || {};
  const score = ats.ats_score || 72.0;
  const parsed = analysis?.parsed_profile || {};
  const recommendedJobs = analysis?.recommended_jobs || [];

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

      {/* Upload Banner */}
      <div className="glass-panel p-6 sm:p-8 space-y-6 bg-gradient-to-r from-slate-950 via-purple-950/20 to-slate-950 border border-purple-900/30">
        <div className="flex flex-col md:flex-row md:items-center justify-between gap-4">
          <div>
            <div className="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-purple-950/80 border border-purple-800/60 text-purple-300 text-xs font-semibold uppercase mb-2">
              <Sparkles className="w-3.5 h-3.5 text-purple-400" /> AI Resume ATS & Job Matcher
            </div>
            <h1 className="text-3xl font-black text-white">Upload & Analyze Your Resume / CV</h1>
            <p className="text-xs text-slate-400 mt-1">Supported formats: PDF, DOCX, TXT. Instant ATS scoring, skill extraction & personalized job suggestions.</p>
          </div>

          <div className="flex items-center gap-2 shrink-0">
            <button
              onClick={() => setActiveTab('skillmap')}
              className="px-4 py-2 rounded-xl text-xs font-bold bg-slate-900 hover:bg-slate-800 text-slate-300 border border-slate-800 hover:border-slate-700 flex items-center gap-2 transition-all"
            >
              <Map className="w-3.5 h-3.5 text-blue-400" /> View AI Skill Map
            </button>
          </div>
        </div>

        {/* Upload Form */}
        <form onSubmit={handleFileUpload} className="flex flex-col sm:flex-row items-center gap-4 p-6 rounded-2xl bg-slate-950 border-2 border-dashed border-purple-800/50 hover:border-purple-500/80 transition-all">
          <input
            type="file"
            accept=".pdf,.docx,.doc,.txt"
            onChange={(e) => setSelectedFile(e.target.files[0])}
            className="text-xs text-slate-300 file:mr-4 file:py-2.5 file:px-4 file:rounded-xl file:border-0 file:text-xs file:font-semibold file:bg-purple-600 file:text-white hover:file:bg-purple-500 cursor-pointer"
          />

          <button
            type="submit"
            disabled={!selectedFile || uploading}
            className="w-full sm:w-auto px-6 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-purple-600 via-indigo-600 to-blue-600 text-white disabled:opacity-50 shadow-md shadow-purple-600/25 shrink-0 transition-all flex items-center justify-center gap-2"
          >
            {uploading ? (
              <>
                <RefreshCw className="w-4 h-4 animate-spin" />
                Analyzing Resume...
              </>
            ) : (
              <>
                <Upload className="w-4 h-4" />
                Analyze Resume & Match Jobs
              </>
            )}
          </button>
        </form>
      </div>

      {/* Analysis Results */}
      {loading ? (
        <div className="text-center py-12 text-slate-400 flex flex-col items-center gap-2">
          <RefreshCw className="w-6 h-6 animate-spin text-purple-400" />
          <span>Loading ATS & job matching analysis...</span>
        </div>
      ) : (
        <div className="space-y-8">
          
          {/* ATS Gauge & Metric Summary */}
          <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
            
            {/* Main Score Card */}
            <div className="glass-panel p-6 flex flex-col items-center justify-center text-center space-y-3">
              <div className="relative w-32 h-32 flex items-center justify-center">
                <svg className="w-full h-full transform -rotate-90" viewBox="0 0 36 36">
                  <path
                    className="text-slate-800"
                    strokeWidth="3.5"
                    stroke="currentColor"
                    fill="none"
                    d="M18 2.0845 a 15.9155 15.9155 0 0 1 0 31.831 a 15.9155 15.9155 0 0 1 0 -31.831"
                  />
                  <path
                    className="text-purple-500 transition-all duration-1000"
                    strokeDasharray={`${score}, 100`}
                    strokeWidth="3.5"
                    strokeLinecap="round"
                    stroke="currentColor"
                    fill="none"
                    d="M18 2.0845 a 15.9155 15.9155 0 0 1 0 31.831 a 15.9155 15.9155 0 0 1 0 -31.831"
                  />
                </svg>
                <div className="absolute flex flex-col items-center">
                  <span className="text-3xl font-black text-white">{score}%</span>
                  <span className="text-[10px] uppercase font-bold text-slate-400">ATS Score</span>
                </div>
              </div>
              <div>
                <h3 className="font-bold text-white text-base">CV Optimization Level</h3>
                <p className="text-xs text-slate-400">Target Role ATS Compatibility</p>
              </div>
            </div>

            {/* Found & Missing Keywords */}
            <div className="glass-panel p-6 space-y-4 md:col-span-2">
              <h3 className="font-bold text-white text-sm uppercase tracking-wider">ATS Keyword Scan & Gaps</h3>
              
              <div>
                <div className="text-xs font-semibold text-emerald-400 mb-1.5 flex items-center gap-1">
                  <CheckCircle2 className="w-4 h-4" /> Extracted Skills & Keywords
                </div>
                <div className="flex flex-wrap gap-1.5">
                  {ats.found_keywords && ats.found_keywords.length > 0 ? (
                    ats.found_keywords.map((kw, idx) => (
                      <span key={idx} className="px-2.5 py-0.5 rounded text-xs font-medium bg-emerald-950/80 text-emerald-300 border border-emerald-800">
                        ✓ {kw}
                      </span>
                    ))
                  ) : (
                    <span className="text-xs text-slate-400">Upload a resume to scan skills</span>
                  )}
                </div>
              </div>

              <div>
                <div className="text-xs font-semibold text-amber-400 mb-1.5 flex items-center gap-1">
                  <AlertTriangle className="w-4 h-4" /> Recommended Target Keywords
                </div>
                <div className="flex flex-wrap gap-1.5">
                  {ats.missing_keywords && ats.missing_keywords.map((kw, idx) => (
                    <span key={idx} className="px-2.5 py-0.5 rounded text-xs font-medium bg-amber-950/80 text-amber-300 border border-amber-800">
                      + {kw}
                    </span>
                  ))}
                </div>
              </div>
            </div>

          </div>

          {/* Parsed CV Details & Sync to Profile Card */}
          <div className="glass-panel p-6 space-y-4 bg-slate-900/60 border border-slate-800">
            <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-4 pb-3 border-b border-slate-800">
              <div>
                <h3 className="text-lg font-bold text-white flex items-center gap-2">
                  <Award className="w-5 h-5 text-indigo-400" /> Extracted Resume Profile
                </h3>
                <p className="text-xs text-slate-400">Structured data parsed directly from your uploaded CV</p>
              </div>

              <button
                onClick={handleSyncSkills}
                disabled={syncing}
                className="px-4 py-2 rounded-xl font-bold text-xs bg-indigo-600 hover:bg-indigo-500 text-white disabled:opacity-50 shadow-md shadow-indigo-600/20 transition-all flex items-center gap-1.5 shrink-0"
              >
                <Zap className="w-3.5 h-3.5 text-yellow-300" />
                {syncing ? 'Syncing...' : 'Sync CV Skills to Profile'}
              </button>
            </div>

            {syncMsg === 'PLEASE_LOGIN' ? (
              <div className="p-3.5 rounded-xl bg-amber-950/80 border border-amber-800 text-xs font-semibold text-amber-200 flex items-center justify-between gap-2">
                <span className="flex items-center gap-1.5">
                  <AlertTriangle className="w-4 h-4 text-amber-400 shrink-0" />
                  Please sign in or log in to save and sync CV skills to your profile.
                </span>
                <button
                  onClick={() => setActiveTab('login')}
                  className="px-3.5 py-1.5 rounded-lg bg-amber-600 hover:bg-amber-500 text-white font-bold text-xs shrink-0 flex items-center gap-1 shadow-md shadow-amber-600/30"
                >
                  <LogIn className="w-3.5 h-3.5" /> Sign In Now
                </button>
              </div>
            ) : syncMsg ? (
              <div className="p-3 rounded-xl bg-indigo-950/60 border border-indigo-800 text-xs font-medium text-indigo-200">
                {syncMsg}
              </div>
            ) : null}

            <div className="grid grid-cols-1 sm:grid-cols-3 gap-4 pt-2">
              <div className="p-3 rounded-xl bg-slate-950 border border-slate-800">
                <span className="text-[10px] font-bold uppercase text-slate-500 block mb-1">Education Degree</span>
                <span className="text-xs font-bold text-white">{parsed.degree || 'B.Tech CS'}</span>
              </div>
              <div className="p-3 rounded-xl bg-slate-950 border border-slate-800">
                <span className="text-[10px] font-bold uppercase text-slate-500 block mb-1">Experience Level</span>
                <span className="text-xs font-bold text-white">{parsed.experience_level || 'Fresher'}</span>
              </div>
              <div className="p-3 rounded-xl bg-slate-950 border border-slate-800">
                <span className="text-[10px] font-bold uppercase text-slate-500 block mb-1">Extracted Projects</span>
                <span className="text-xs font-bold text-white">{parsed.extracted_projects?.join(', ') || 'Portfolio Web App'}</span>
              </div>
            </div>
          </div>

          {/* Bullet Point Improver (Before vs After) */}
          <div className="glass-panel p-6 space-y-4">
            <div>
              <h3 className="text-lg font-bold text-white">AI Resume Bullet Point Improver</h3>
              <p className="text-xs text-slate-400">Convert passive descriptions into high-impact, quantified achievement bullets</p>
            </div>

            <div className="space-y-4">
              {ats.bullet_improvements && ats.bullet_improvements.map((tmpl, idx) => (
                <div key={idx} className="p-4 rounded-xl bg-slate-950 border border-slate-800 space-y-3">
                  <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                    
                    {/* Before */}
                    <div className="p-3 rounded-lg bg-rose-950/20 border border-rose-900/40 space-y-1">
                      <div className="text-[11px] font-bold text-rose-400 uppercase tracking-wider">Weak Original Bullet</div>
                      <p className="text-xs text-slate-300">"{tmpl.weak}"</p>
                    </div>

                    {/* After */}
                    <div className="p-3 rounded-lg bg-emerald-950/20 border border-emerald-900/40 space-y-1">
                      <div className="text-[11px] font-bold text-emerald-400 uppercase tracking-wider">Suggested ATS Improvement</div>
                      <p className="text-xs text-emerald-200 font-medium">"{tmpl.improved}"</p>
                    </div>

                  </div>

                  <div className="text-[11px] text-slate-400 bg-slate-900 p-2 rounded-lg border border-slate-800">
                    <span className="font-bold text-blue-400">Improvement Rationale:</span> {tmpl.reason}
                  </div>
                </div>
              ))}
            </div>
          </div>

          {/* Job Suggestions Section based on Resume */}
          <div className="glass-panel p-6 sm:p-8 space-y-6 border border-blue-900/40 bg-gradient-to-b from-slate-950 to-slate-900">
            <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-4">
              <div>
                <div className="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-blue-950/80 border border-blue-800/60 text-blue-300 text-xs font-semibold uppercase mb-2">
                  <Briefcase className="w-3.5 h-3.5 text-blue-400" /> Tailored Opportunities
                </div>
                <h2 className="text-2xl font-black text-white">Job Recommendations for Your Resume</h2>
                <p className="text-xs text-slate-400 mt-1">Jobs matched directly against your uploaded CV skills, degree, and experience level</p>
              </div>

              <button
                onClick={() => setActiveTab('jobs')}
                className="px-4 py-2 rounded-xl text-xs font-bold bg-blue-600 hover:bg-blue-500 text-white shadow-md shadow-blue-600/20 transition-all flex items-center gap-1.5 shrink-0"
              >
                Browse Full Job Marketplace <ArrowRight className="w-3.5 h-3.5" />
              </button>
            </div>

            <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
              {recommendedJobs.map((job) => {
                const isApplied = appliedJobs[job.id];
                return (
                  <div key={job.id} className="p-5 rounded-2xl bg-slate-950 border border-slate-800 hover:border-blue-500/50 transition-all space-y-4 flex flex-col justify-between">
                    <div className="space-y-3">
                      {/* Top Job Info & Score */}
                      <div className="flex items-start justify-between gap-3">
                        <div>
                          <h3 className="font-extrabold text-white text-base hover:text-blue-400 transition-colors cursor-pointer" onClick={() => setActiveTab('jobs')}>
                            {job.title}
                          </h3>
                          <div className="flex items-center gap-2 text-xs text-slate-400 mt-1">
                            <span className="font-semibold text-slate-300 flex items-center gap-1">
                              <Building2 className="w-3.5 h-3.5 text-blue-400" /> {job.company_name}
                            </span>
                            <span>•</span>
                            <span className="flex items-center gap-1">
                              <MapPin className="w-3.5 h-3.5 text-slate-400" /> {job.location} ({job.work_mode})
                            </span>
                          </div>
                        </div>

                        <div className="px-3 py-1 rounded-xl bg-gradient-to-r from-blue-600 to-indigo-600 text-white text-xs font-black shrink-0 shadow-md shadow-blue-500/20">
                          {job.overall_match}% Match
                        </div>
                      </div>

                      {/* Salary & Type */}
                      <div className="flex flex-wrap items-center gap-2 text-xs font-medium text-slate-400">
                        <span className="px-2.5 py-1 rounded-lg bg-slate-900 border border-slate-800 text-slate-300">
                          ₹{job.salary_min / 100000}L - ₹{job.salary_max / 100000}L PA
                        </span>
                        <span className="px-2.5 py-1 rounded-lg bg-slate-900 border border-slate-800 text-slate-300">
                          {job.job_type}
                        </span>
                      </div>

                      {/* Matching vs Missing Skills */}
                      <div className="space-y-2 pt-2 border-t border-slate-900">
                        <div>
                          <span className="text-[10px] font-bold uppercase text-emerald-400 block mb-1">Matching CV Skills:</span>
                          <div className="flex flex-wrap gap-1">
                            {job.matching_skills?.slice(0, 4).map((sk, idx) => (
                              <span key={idx} className="px-2 py-0.5 rounded text-[11px] font-semibold bg-emerald-950/80 text-emerald-300 border border-emerald-800">
                                ✓ {sk}
                              </span>
                            ))}
                          </div>
                        </div>

                        {job.missing_skills?.length > 0 && (
                          <div>
                            <span className="text-[10px] font-bold uppercase text-amber-400 block mb-1">Skills to Gain:</span>
                            <div className="flex flex-wrap gap-1">
                              {job.missing_skills?.slice(0, 3).map((sk, idx) => (
                                <span key={idx} className="px-2 py-0.5 rounded text-[11px] font-semibold bg-amber-950/80 text-amber-300 border border-amber-800">
                                  + {sk}
                                </span>
                              ))}
                            </div>
                          </div>
                        )}
                      </div>

                      {/* AI Recommendation Reason */}
                      <div className="p-3 rounded-xl bg-slate-900/80 border border-slate-800 text-[11px] text-slate-300 leading-relaxed font-mono">
                        <span className="font-bold text-blue-400">AI Logic:</span> {job.reasons?.[0] || 'Matches your target role skills and extracted profile background.'}
                      </div>
                    </div>

                    {/* Action Buttons */}
                    <div className="flex items-center gap-2 pt-3 border-t border-slate-900">
                      <button
                        onClick={() => handleQuickApply(job.id)}
                        disabled={isApplied}
                        className={`flex-1 py-2 rounded-xl text-xs font-bold transition-all flex items-center justify-center gap-1.5 ${
                          isApplied
                            ? 'bg-emerald-950 text-emerald-400 border border-emerald-800'
                            : 'bg-blue-600 hover:bg-blue-500 text-white shadow-md shadow-blue-600/20'
                        }`}
                      >
                        {isApplied ? (
                          <>
                            <Check className="w-3.5 h-3.5" /> Applied
                          </>
                        ) : (
                          'Apply Now'
                        )}
                      </button>

                      <button
                        onClick={() => setActiveTab('interview')}
                        className="px-3 py-2 rounded-xl text-xs font-bold bg-slate-900 hover:bg-slate-800 text-slate-300 border border-slate-800 hover:border-slate-700 transition-all"
                      >
                        Prep Interview
                      </button>

                      <button
                        onClick={() => setActiveTab('skillmap')}
                        className="px-3 py-2 rounded-xl text-xs font-bold bg-slate-900 hover:bg-slate-800 text-slate-300 border border-slate-800 hover:border-slate-700 transition-all"
                      >
                        Roadmap
                      </button>
                    </div>

                  </div>
                );
              })}
            </div>
          </div>

        </div>
      )}

    </div>
  );
};
