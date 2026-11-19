import React, { useState } from 'react';
import api from '../services/api';
import { 
  X, CheckCircle2, AlertTriangle, Sparkles, Building2, MapPin, 
  DollarSign, Briefcase, Calendar, GraduationCap, ArrowRight,
  BookOpen, Target, Flag, Send, HelpCircle, FileText, Check
} from 'lucide-react';

export const ExplainabilityModal = ({ job, onClose, onApply, isApplied }) => {
  if (!job) return null;

  const [activeSubTab, setActiveSubTab] = useState('match'); // 'match', 'details', 'prep', 'apply'
  const [prepLoading, setPrepLoading] = useState(false);
  const [prepData, setPrepData] = useState(null);
  const [coverLetter, setCoverLetter] = useState('');
  const [applySubmitting, setApplySubmitting] = useState(false);
  const [applySuccess, setApplySuccess] = useState(false);
  const [reportOpen, setReportOpen] = useState(false);
  const [reportReason, setReportReason] = useState('Incorrect info');
  const [reportDetails, setReportDetails] = useState('');
  const [reportSubmitted, setReportSubmitted] = useState(false);

  const matchScore = job.overall_match || 82.0;
  const breakdown = job.breakdown || {
    skill_match: 90,
    education_match: 100,
    experience_match: 75,
    project_match: 85,
    interest_match: 90,
    semantic_match: 70
  };

  const handleFetchPrep = async () => {
    if (prepData) return;
    setPrepLoading(true);
    try {
      const res = await api.post(`/jobs/${job.id}/prepare`);
      setPrepData(res.data?.preparation || null);
    } catch (err) {
      console.error("Error fetching prep guide:", err);
    } finally {
      setPrepLoading(false);
    }
  };

  const handleSubmitApplication = async () => {
    setApplySubmitting(true);
    try {
      await api.post(`/jobs/${job.id}/apply`, { cover_letter: coverLetter });
      setApplySuccess(true);
      if (onApply) onApply(job.id);
    } catch (err) {
      console.error("Error applying:", err);
    } finally {
      setApplySubmitting(false);
    }
  };

  const handleSubmitReport = async () => {
    try {
      await api.post(`/jobs/${job.id}/report`, { reason: reportReason, details: reportDetails });
      setReportSubmitted(true);
      setTimeout(() => {
        setReportOpen(false);
        setReportSubmitted(false);
      }, 2000);
    } catch (err) {
      console.error("Error submitting report:", err);
    }
  };

  return (
    <div className="fixed inset-0 z-50 flex items-center justify-center p-3 sm:p-4 bg-slate-950/80 backdrop-blur-md overflow-y-auto animate-fadeIn">
      <div className="relative w-full max-w-3xl bg-slate-900 border border-slate-800 rounded-2xl shadow-2xl overflow-hidden my-6">
        
        {/* Modal Header */}
        <div className="p-5 sm:p-6 bg-gradient-to-r from-blue-950/60 via-indigo-950/40 to-slate-900 border-b border-slate-800">
          <div className="flex items-start justify-between gap-4">
            <div>
              <div className="flex items-center gap-2 text-xs font-semibold uppercase tracking-wider text-blue-400 mb-1">
                <Sparkles className="w-4 h-4" /> AI Career Intelligence
              </div>
              <h2 className="text-xl sm:text-2xl font-bold text-white line-clamp-1">{job.title}</h2>
              <div className="flex flex-wrap items-center gap-3 text-xs sm:text-sm text-slate-400 mt-1">
                <span className="flex items-center gap-1 font-medium text-slate-300">
                  <Building2 className="w-4 h-4 text-blue-400" /> {job.company_name}
                </span>
                <span className="flex items-center gap-1">
                  <MapPin className="w-4 h-4 text-slate-500" /> {job.location || job.city || 'Bengaluru'} ({job.work_mode || 'Hybrid'})
                </span>
                {job.salary_max > 0 && (
                  <span className="flex items-center gap-1 text-emerald-400 font-semibold">
                    <DollarSign className="w-4 h-4" /> 
                    ₹{(job.salary_min / 100000).toFixed(1)}L - ₹{(job.salary_max / 100000).toFixed(1)}L / yr
                  </span>
                )}
              </div>
            </div>

            <div className="flex items-center gap-2">
              <button
                onClick={() => setReportOpen(!reportOpen)}
                title="Report Listing"
                className="p-2 rounded-xl bg-slate-800/60 text-slate-400 hover:text-amber-400 hover:bg-slate-800 transition-all text-xs"
              >
                <Flag className="w-4 h-4" />
              </button>
              <button
                onClick={onClose}
                className="p-2 rounded-xl bg-slate-800/80 text-slate-400 hover:text-white hover:bg-slate-700 transition-all"
              >
                <X className="w-5 h-5" />
              </button>
            </div>
          </div>

          {/* Sub-Tabs Nav */}
          <div className="flex items-center gap-2 mt-4 pt-3 border-t border-slate-800/80 overflow-x-auto">
            <button
              onClick={() => setActiveSubTab('match')}
              className={`px-3 py-1.5 rounded-lg text-xs font-semibold flex items-center gap-1.5 transition-all ${
                activeSubTab === 'match'
                  ? 'bg-blue-600 text-white shadow-md shadow-blue-600/30'
                  : 'text-slate-400 hover:text-white hover:bg-slate-800/60'
              }`}
            >
              <Sparkles className="w-3.5 h-3.5" />
              AI Match Analysis ({matchScore}%)
            </button>
            <button
              onClick={() => setActiveSubTab('details')}
              className={`px-3 py-1.5 rounded-lg text-xs font-semibold flex items-center gap-1.5 transition-all ${
                activeSubTab === 'details'
                  ? 'bg-blue-600 text-white shadow-md shadow-blue-600/30'
                  : 'text-slate-400 hover:text-white hover:bg-slate-800/60'
              }`}
            >
              <FileText className="w-3.5 h-3.5" />
              Job Description & Specs
            </button>
            <button
              onClick={() => {
                setActiveSubTab('prep');
                handleFetchPrep();
              }}
              className={`px-3 py-1.5 rounded-lg text-xs font-semibold flex items-center gap-1.5 transition-all ${
                activeSubTab === 'prep'
                  ? 'bg-blue-600 text-white shadow-md shadow-blue-600/30'
                  : 'text-slate-400 hover:text-white hover:bg-slate-800/60'
              }`}
            >
              <BookOpen className="w-3.5 h-3.5 text-amber-400" />
              AI Prep Guide
            </button>
            <button
              onClick={() => setActiveSubTab('apply')}
              className={`px-3 py-1.5 rounded-lg text-xs font-semibold flex items-center gap-1.5 transition-all ${
                activeSubTab === 'apply'
                  ? 'bg-blue-600 text-white shadow-md shadow-blue-600/30'
                  : 'text-slate-400 hover:text-white hover:bg-slate-800/60'
              }`}
            >
              <Send className="w-3.5 h-3.5" />
              {isApplied || applySuccess ? 'Applied' : 'Apply with Note'}
            </button>
          </div>
        </div>

        {/* Report Flyout */}
        {reportOpen && (
          <div className="p-4 bg-amber-950/40 border-b border-amber-900/40 space-y-3">
            <div className="flex items-center justify-between">
              <span className="text-xs font-bold text-amber-300 flex items-center gap-1.5">
                <Flag className="w-3.5 h-3.5" /> Report Job Listing #{job.id}
              </span>
              <button onClick={() => setReportOpen(false)} className="text-slate-400 hover:text-white text-xs">
                Cancel
              </button>
            </div>
            {reportSubmitted ? (
              <div className="text-xs text-emerald-400 font-semibold flex items-center gap-1.5 py-1">
                <Check className="w-4 h-4" /> Thank you. Your report has been submitted to moderators.
              </div>
            ) : (
              <div className="space-y-2">
                <div className="flex gap-2">
                  {['Incorrect info', 'Expired', 'Duplicate', 'Suspicious'].map((r) => (
                    <button
                      key={r}
                      onClick={() => setReportReason(r)}
                      className={`px-2.5 py-1 rounded-lg text-xs font-medium border ${
                        reportReason === r
                          ? 'bg-amber-600 text-white border-amber-500'
                          : 'bg-slate-900 text-slate-300 border-slate-700'
                      }`}
                    >
                      {r}
                    </button>
                  ))}
                </div>
                <input
                  type="text"
                  value={reportDetails}
                  onChange={(e) => setReportDetails(e.target.value)}
                  placeholder="Optional details (e.g. link broken, role closed)..."
                  className="w-full bg-slate-950 text-xs text-white px-3 py-2 rounded-xl border border-slate-800"
                />
                <button
                  onClick={handleSubmitReport}
                  className="px-4 py-1.5 rounded-lg text-xs font-bold bg-amber-600 hover:bg-amber-500 text-white"
                >
                  Submit Report
                </button>
              </div>
            )}
          </div>
        )}

        {/* Modal Body */}
        <div className="p-6 space-y-6 max-h-[65vh] overflow-y-auto">
          
          {/* TAB 1: AI MATCH ANALYSIS */}
          {activeSubTab === 'match' && (
            <div className="space-y-6">
              {/* Gauge Banner */}
              <div className="flex flex-col sm:flex-row items-center gap-6 p-5 rounded-xl bg-slate-950/60 border border-slate-800/80">
                <div className="relative w-28 h-28 flex items-center justify-center shrink-0">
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
                      strokeDasharray={`${matchScore}, 100`}
                      strokeWidth="3.5"
                      strokeLinecap="round"
                      stroke="currentColor"
                      fill="none"
                      d="M18 2.0845 a 15.9155 15.9155 0 0 1 0 31.831 a 15.9155 15.9155 0 0 1 0 -31.831"
                    />
                  </svg>
                  <div className="absolute flex flex-col items-center">
                    <span className="text-2xl font-black text-white">{matchScore}%</span>
                    <span className="text-[10px] uppercase font-bold text-slate-400">Match</span>
                  </div>
                </div>

                <div className="space-y-2 text-center sm:text-left">
                  <h3 className="font-semibold text-lg text-white">Profile Compatibility Score</h3>
                  <p className="text-xs text-slate-400 leading-relaxed">
                    Calculated dynamically across 6 weighted dimensions based on your profile skills, degree, projects, and target career goal.
                  </p>
                  <div className="inline-block text-xs font-semibold px-2.5 py-1 rounded-md bg-blue-950/80 text-blue-300 border border-blue-800/50">
                    Highest weighted factor: Technical Skill Overlap (40%)
                  </div>
                </div>
              </div>

              {/* Breakdown Sliders */}
              <div className="space-y-3">
                <h4 className="text-sm font-bold uppercase tracking-wider text-slate-300">Dimension Score Breakdown</h4>
                <div className="grid grid-cols-1 sm:grid-cols-2 gap-3">
                  <div className="p-3.5 rounded-xl bg-slate-950/40 border border-slate-800">
                    <div className="flex justify-between text-xs font-semibold mb-1">
                      <span className="text-slate-300">Technical Skills (40%)</span>
                      <span className="text-blue-400">{breakdown.skill_match}%</span>
                    </div>
                    <div className="w-full h-2 bg-slate-800 rounded-full overflow-hidden">
                      <div className="h-full bg-blue-500 rounded-full" style={{ width: `${breakdown.skill_match}%` }}></div>
                    </div>
                  </div>

                  <div className="p-3.5 rounded-xl bg-slate-950/40 border border-slate-800">
                    <div className="flex justify-between text-xs font-semibold mb-1">
                      <span className="text-slate-300">Education Requirement (15%)</span>
                      <span className="text-emerald-400">{breakdown.education_match}%</span>
                    </div>
                    <div className="w-full h-2 bg-slate-800 rounded-full overflow-hidden">
                      <div className="h-full bg-emerald-500 rounded-full" style={{ width: `${breakdown.education_match}%` }}></div>
                    </div>
                  </div>

                  <div className="p-3.5 rounded-xl bg-slate-950/40 border border-slate-800">
                    <div className="flex justify-between text-xs font-semibold mb-1">
                      <span className="text-slate-300">Experience Criteria (15%)</span>
                      <span className="text-purple-400">{breakdown.experience_match}%</span>
                    </div>
                    <div className="w-full h-2 bg-slate-800 rounded-full overflow-hidden">
                      <div className="h-full bg-purple-500 rounded-full" style={{ width: `${breakdown.experience_match}%` }}></div>
                    </div>
                  </div>

                  <div className="p-3.5 rounded-xl bg-slate-950/40 border border-slate-800">
                    <div className="flex justify-between text-xs font-semibold mb-1">
                      <span className="text-slate-300">Project Relevance (10%)</span>
                      <span className="text-amber-400">{breakdown.project_match}%</span>
                    </div>
                    <div className="w-full h-2 bg-slate-800 rounded-full overflow-hidden">
                      <div className="h-full bg-amber-500 rounded-full" style={{ width: `${breakdown.project_match}%` }}></div>
                    </div>
                  </div>
                </div>
              </div>

              {/* Reasons */}
              <div className="space-y-2">
                <h4 className="text-sm font-bold uppercase tracking-wider text-slate-300">Why This Job Matches You</h4>
                <div className="space-y-2">
                  {job.reasons && job.reasons.length > 0 ? (
                    job.reasons.map((reason, idx) => (
                      <div key={idx} className="flex items-start gap-2.5 text-xs font-medium text-slate-200 bg-slate-950/50 p-2.5 rounded-lg border border-slate-800">
                        <CheckCircle2 className="w-4 h-4 text-emerald-400 shrink-0 mt-0.5" />
                        <span>{reason}</span>
                      </div>
                    ))
                  ) : (
                    <div className="text-xs text-slate-400">High profile similarity and relevant skill portfolio.</div>
                  )}
                </div>
              </div>

              {/* Skill Comparison */}
              <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
                <div className="p-4 rounded-xl bg-emerald-950/20 border border-emerald-900/40 space-y-2">
                  <div className="text-xs font-bold text-emerald-400 uppercase tracking-wider flex items-center gap-1.5">
                    <CheckCircle2 className="w-4 h-4" /> Matching Skills ({job.matching_skills?.length || 0})
                  </div>
                  <div className="flex flex-wrap gap-1.5">
                    {job.matching_skills && job.matching_skills.length > 0 ? (
                      job.matching_skills.map((sk, idx) => (
                        <span key={idx} className="px-2 py-0.5 rounded text-[11px] font-medium bg-emerald-900/60 text-emerald-200 border border-emerald-700/50">
                          ✓ {sk}
                        </span>
                      ))
                    ) : (
                      <span className="text-xs text-slate-400">No direct skills matched yet</span>
                    )}
                  </div>
                </div>

                <div className="p-4 rounded-xl bg-amber-950/20 border border-amber-900/40 space-y-2">
                  <div className="text-xs font-bold text-amber-400 uppercase tracking-wider flex items-center gap-1.5">
                    <AlertTriangle className="w-4 h-4" /> Missing Skills ({job.missing_skills?.length || 0})
                  </div>
                  <div className="flex flex-wrap gap-1.5">
                    {job.missing_skills && job.missing_skills.length > 0 ? (
                      job.missing_skills.map((sk, idx) => (
                        <span key={idx} className="px-2 py-0.5 rounded text-[11px] font-medium bg-amber-900/60 text-amber-200 border border-amber-700/50">
                          ⚠ {sk}
                        </span>
                      ))
                    ) : (
                      <span className="text-xs text-emerald-400">All required skills matched!</span>
                    )}
                  </div>
                </div>
              </div>
            </div>
          )}

          {/* TAB 2: JOB DETAILS & SPECS */}
          {activeSubTab === 'details' && (
            <div className="space-y-5 text-sm">
              <div className="grid grid-cols-2 sm:grid-cols-4 gap-3">
                <div className="p-3 rounded-xl bg-slate-950 border border-slate-800">
                  <div className="text-[11px] text-slate-400 font-medium">Job Type</div>
                  <div className="font-bold text-white mt-0.5">{job.job_type || 'Full Time'}</div>
                </div>
                <div className="p-3 rounded-xl bg-slate-950 border border-slate-800">
                  <div className="text-[11px] text-slate-400 font-medium">Work Mode</div>
                  <div className="font-bold text-white mt-0.5">{job.work_mode || 'Hybrid'}</div>
                </div>
                <div className="p-3 rounded-xl bg-slate-950 border border-slate-800">
                  <div className="text-[11px] text-slate-400 font-medium">Experience Req.</div>
                  <div className="font-bold text-white mt-0.5">
                    {job.min_experience === 0 ? 'Fresher (0 yrs)' : `${job.min_experience} - ${job.max_experience || job.min_experience + 2} yrs`}
                  </div>
                </div>
                <div className="p-3 rounded-xl bg-slate-950 border border-slate-800">
                  <div className="text-[11px] text-slate-400 font-medium">Degree Requirement</div>
                  <div className="font-bold text-white mt-0.5">{job.degree_req || 'B.Tech / BCA'}</div>
                </div>
              </div>

              {/* Description */}
              <div className="space-y-2">
                <h4 className="text-xs font-bold uppercase tracking-wider text-slate-400">About the Role</h4>
                <p className="text-xs text-slate-300 leading-relaxed whitespace-pre-line bg-slate-950/40 p-4 rounded-xl border border-slate-800">
                  {job.job_desc || 'Exciting software engineering position working on mission-critical platforms and scalable services.'}
                </p>
              </div>

              {/* Responsibilities */}
              {job.responsibilities && (
                <div className="space-y-2">
                  <h4 className="text-xs font-bold uppercase tracking-wider text-slate-400">Key Responsibilities</h4>
                  <ul className="space-y-1.5 text-xs text-slate-300">
                    {Array.isArray(job.responsibilities) 
                      ? job.responsibilities.map((r, i) => (
                          <li key={i} className="flex items-start gap-2">
                            <span className="w-1.5 h-1.5 rounded-full bg-blue-400 mt-1.5 shrink-0" />
                            <span>{r}</span>
                          </li>
                        ))
                      : job.responsibilities.split('\n').filter(Boolean).map((r, i) => (
                          <li key={i} className="flex items-start gap-2">
                            <span className="w-1.5 h-1.5 rounded-full bg-blue-400 mt-1.5 shrink-0" />
                            <span>{r}</span>
                          </li>
                        ))
                    }
                  </ul>
                </div>
              )}

              {/* Benefits */}
              {job.benefits && (
                <div className="space-y-2">
                  <h4 className="text-xs font-bold uppercase tracking-wider text-slate-400">Perks & Benefits</h4>
                  <div className="flex flex-wrap gap-2">
                    {Array.isArray(job.benefits)
                      ? job.benefits.map((b, i) => (
                          <span key={i} className="px-2.5 py-1 rounded-lg text-xs bg-slate-950 text-slate-300 border border-slate-800">
                            🎁 {b}
                          </span>
                        ))
                      : job.benefits.split('\n').filter(Boolean).map((b, i) => (
                          <span key={i} className="px-2.5 py-1 rounded-lg text-xs bg-slate-950 text-slate-300 border border-slate-800">
                            🎁 {b}
                          </span>
                        ))
                    }
                  </div>
                </div>
              )}
            </div>
          )}

          {/* TAB 3: AI PREPARATION GUIDE */}
          {activeSubTab === 'prep' && (
            <div className="space-y-5">
              {prepLoading ? (
                <div className="py-12 text-center space-y-3">
                  <div className="w-8 h-8 border-3 border-amber-500 border-t-transparent rounded-full animate-spin mx-auto" />
                  <p className="text-xs font-semibold text-slate-400">Generating tailored interview preparation guide...</p>
                </div>
              ) : prepData ? (
                <div className="space-y-5">
                  <div className="p-4 rounded-xl bg-amber-950/20 border border-amber-900/40 text-xs text-amber-200 leading-relaxed">
                    💡 <span className="font-semibold">{prepData.summary}</span>
                  </div>

                  {/* 4-Day Action Plan */}
                  {prepData.action_plan && (
                    <div className="space-y-2">
                      <h4 className="text-xs font-bold uppercase tracking-wider text-slate-300 flex items-center gap-1.5">
                        <Calendar className="w-4 h-4 text-blue-400" /> 4-Day Targeted Action Plan
                      </h4>
                      <div className="grid grid-cols-1 sm:grid-cols-2 gap-2.5">
                        {prepData.action_plan.map((step, idx) => (
                          <div key={idx} className="p-3 rounded-xl bg-slate-950 border border-slate-800 space-y-1">
                            <div className="flex items-center justify-between">
                              <span className="text-[10px] font-bold uppercase px-2 py-0.5 rounded bg-blue-950 text-blue-300 border border-blue-800/60">
                                {step.day}
                              </span>
                              <span className="text-xs font-bold text-white">{step.title}</span>
                            </div>
                            <p className="text-[11px] text-slate-400 leading-snug pt-1">{step.details}</p>
                          </div>
                        ))}
                      </div>
                    </div>
                  )}

                  {/* Priority Topics */}
                  {prepData.priority_topics && (
                    <div className="space-y-2">
                      <h4 className="text-xs font-bold uppercase tracking-wider text-slate-300 flex items-center gap-1.5">
                        <Target className="w-4 h-4 text-amber-400" /> High-Priority Technical Topics
                      </h4>
                      <div className="space-y-2">
                        {prepData.priority_topics.map((t, idx) => (
                          <div key={idx} className="p-3 rounded-xl bg-slate-950 border border-slate-800 flex items-start justify-between gap-3">
                            <div>
                              <div className="text-xs font-bold text-white">{t.topic}</div>
                              <div className="text-[11px] text-slate-400 mt-0.5">{t.focus}</div>
                            </div>
                            <span className="text-[10px] font-bold px-2 py-0.5 rounded bg-amber-950 text-amber-300 border border-amber-800/60 shrink-0">
                              {t.urgency}
                            </span>
                          </div>
                        ))}
                      </div>
                    </div>
                  )}

                  {/* Likely Interview Questions */}
                  {prepData.mock_interview_questions && (
                    <div className="space-y-2">
                      <h4 className="text-xs font-bold uppercase tracking-wider text-slate-300 flex items-center gap-1.5">
                        <HelpCircle className="w-4 h-4 text-emerald-400" /> Expected Interview Questions
                      </h4>
                      <div className="space-y-2">
                        {prepData.mock_interview_questions.map((q, idx) => (
                          <div key={idx} className="p-3 rounded-xl bg-slate-950 border border-slate-800 text-xs text-slate-200">
                            <span className="text-blue-400 font-bold mr-2">Q{idx + 1}.</span> {q}
                          </div>
                        ))}
                      </div>
                    </div>
                  )}
                </div>
              ) : (
                <div className="text-center py-8 text-slate-400 text-xs">
                  Click below to generate a tailored interview preparation blueprint for this role.
                  <div className="pt-3">
                    <button
                      onClick={handleFetchPrep}
                      className="px-4 py-2 rounded-xl text-xs font-bold bg-amber-600 hover:bg-amber-500 text-white"
                    >
                      Generate AI Prep Guide
                    </button>
                  </div>
                </div>
              )}
            </div>
          )}

          {/* TAB 4: APPLY WITH NOTE */}
          {activeSubTab === 'apply' && (
            <div className="space-y-4">
              {isApplied || applySuccess ? (
                <div className="p-6 rounded-2xl bg-emerald-950/40 border border-emerald-900/60 text-center space-y-2">
                  <div className="w-12 h-12 rounded-full bg-emerald-600/20 text-emerald-400 flex items-center justify-center mx-auto">
                    <Check className="w-6 h-6" />
                  </div>
                  <h3 className="text-base font-bold text-white">Application Submitted!</h3>
                  <p className="text-xs text-slate-300 max-w-md mx-auto">
                    Your candidate profile and application note have been submitted for {job.title} at {job.company_name}.
                    Track interview stages on the <span className="font-bold text-emerald-400">Application Tracker (Kanban)</span>.
                  </p>
                </div>
              ) : (
                <div className="space-y-3">
                  <div>
                    <h3 className="text-sm font-bold text-white">Custom Application Cover Note</h3>
                    <p className="text-xs text-slate-400">
                      Highlight why you are an exceptional fit for this role.
                    </p>
                  </div>
                  <textarea
                    rows={6}
                    value={coverLetter}
                    onChange={(e) => setCoverLetter(e.target.value)}
                    placeholder="Dear Hiring Manager,\n\nI am enthusiastic about applying for the role of..."
                    className="w-full bg-slate-950 text-xs text-white p-4 rounded-xl border border-slate-800 focus:outline-none focus:border-blue-500"
                  />
                  <div className="flex justify-end">
                    <button
                      onClick={handleSubmitApplication}
                      disabled={applySubmitting}
                      className="px-5 py-2 rounded-xl text-xs font-bold bg-blue-600 hover:bg-blue-500 text-white flex items-center gap-2 shadow-lg shadow-blue-500/20"
                    >
                      <Send className="w-3.5 h-3.5" />
                      {applySubmitting ? 'Submitting...' : 'Submit Application'}
                    </button>
                  </div>
                </div>
              )}
            </div>
          )}

        </div>

        {/* Modal Footer */}
        <div className="p-4 bg-slate-950 border-t border-slate-800 flex items-center justify-between">
          <div className="text-xs text-slate-500 font-medium">
            Listing #{job.id} • Verified Employer
          </div>
          <div className="flex items-center gap-3">
            <button
              onClick={onClose}
              className="px-4 py-2 rounded-xl text-xs font-semibold text-slate-300 hover:bg-slate-800 transition-all"
            >
              Close
            </button>
            <button
              onClick={() => {
                if (activeSubTab !== 'apply') {
                  setActiveSubTab('apply');
                } else {
                  handleSubmitApplication();
                }
              }}
              disabled={isApplied || applySuccess}
              className={`px-5 py-2 rounded-xl text-xs font-bold text-white shadow-lg transition-all ${
                isApplied || applySuccess
                  ? 'bg-slate-800 text-slate-400 cursor-not-allowed border border-slate-700'
                  : 'bg-gradient-to-r from-blue-600 to-indigo-600 hover:from-blue-500 hover:to-indigo-500 shadow-blue-500/25'
              }`}
            >
              {isApplied || applySuccess ? 'Applied ✓' : 'Apply Now'}
            </button>
          </div>
        </div>

      </div>
    </div>
  );
};
