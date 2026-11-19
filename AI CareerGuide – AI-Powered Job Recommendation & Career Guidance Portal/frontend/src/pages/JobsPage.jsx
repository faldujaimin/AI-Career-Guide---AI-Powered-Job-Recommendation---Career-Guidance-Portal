import React, { useState, useEffect } from 'react';
import api from '../services/api';
import { JobCard } from '../components/JobCard';
import { ExplainabilityModal } from '../components/ExplainabilityModal';
import { 
  Briefcase, Search, Filter, MapPin, DollarSign, Sparkles, ArrowLeft,
  Kanban, Building2, Bell, Bookmark, Plus, CheckCircle2, Clock, 
  ChevronRight, ExternalLink, Trash2, Edit3, Save, X, Layers
} from 'lucide-react';

export const JobsPage = ({ setActiveTab, initialSubTab = 'recommended' }) => {
  const [subTab, setSubTab] = useState(initialSubTab); // 'recommended', 'browse', 'tracker', 'companies', 'alerts', 'saved'
  
  // Jobs state
  const [recommendedJobs, setRecommendedJobs] = useState([]);
  const [browseJobs, setBrowseJobs] = useState([]);
  const [savedJobs, setSavedJobs] = useState([]);
  const [appliedJobIds, setAppliedJobIds] = useState([]);
  const [selectedJob, setSelectedJob] = useState(null);
  const [loading, setLoading] = useState(true);

  // Filter state for Browse tab
  const [search, setSearch] = useState('');
  const [selectedCategory, setSelectedCategory] = useState('All');
  const [categories, setCategories] = useState([]);
  const [workMode, setWorkMode] = useState('All');
  const [jobType, setJobType] = useState('All');
  const [sortBy, setSortBy] = useState('newest');

  // Kanban Tracker state
  const [applications, setApplications] = useState([]);
  const [trackerSummary, setTrackerSummary] = useState(null);
  const [trackerLoading, setTrackerLoading] = useState(false);
  const [editingAppId, setEditingAppId] = useState(null);
  const [editNextStep, setEditNextStep] = useState('');
  const [editNotes, setEditNotes] = useState('');

  // Companies state
  const [companies, setCompanies] = useState([]);
  const [companiesLoading, setCompaniesLoading] = useState(false);

  // Job Alerts state
  const [alerts, setAlerts] = useState([]);
  const [alertsLoading, setAlertsLoading] = useState(false);
  const [showAlertModal, setShowAlertModal] = useState(false);
  const [newAlert, setNewAlert] = useState({
    keywords: '',
    location: '',
    work_mode: 'Any',
    job_type: 'Full Time',
    min_salary: '',
    frequency: 'Daily'
  });

  // Fetch initial data
  useEffect(() => {
    fetchInitialData();
  }, []);

  // Fetch when filters change
  useEffect(() => {
    if (subTab === 'browse') {
      fetchBrowseJobs();
    }
  }, [search, selectedCategory, workMode, jobType, sortBy, subTab]);

  // Fetch subtab specific data
  useEffect(() => {
    if (subTab === 'tracker') {
      fetchTrackerData();
    } else if (subTab === 'companies') {
      fetchCompanies();
    } else if (subTab === 'alerts') {
      fetchAlerts();
    } else if (subTab === 'saved') {
      fetchSavedJobsList();
    }
  }, [subTab]);

  const fetchInitialData = async () => {
    setLoading(true);
    try {
      // 1. Fetch recommendations
      const recRes = await api.get('/jobs/recommended');
      setRecommendedJobs(recRes.data || []);

      // 2. Fetch categories
      const catRes = await api.get('/jobs/categories');
      setCategories(catRes.data || []);

      // 3. Fetch saved jobs list
      const savedRes = await api.get('/jobs/saved');
      const savedList = savedRes.data || [];
      setSavedJobs(savedList.map(j => j.id));

      // 4. Fetch user applications
      const appsRes = await api.get('/marketplace/applications');
      const appsList = appsRes.data || [];
      setAppliedJobIds(appsList.map(a => a.job_id));
      setApplications(appsList);
    } catch (err) {
      console.error("Error fetching jobs initial data:", err);
    } finally {
      setLoading(false);
    }
  };

  const fetchBrowseJobs = async () => {
    try {
      const params = {};
      if (search) params.search = search;
      if (selectedCategory !== 'All') params.category = selectedCategory;
      if (workMode !== 'All') params.work_mode = workMode;
      if (jobType !== 'All') params.job_type = jobType;
      if (sortBy) params.sort_by = sortBy;

      const res = await api.get('/jobs', { params });
      setBrowseJobs(res.data?.jobs || []);
    } catch (err) {
      console.error("Error fetching browse jobs:", err);
    }
  };

  const fetchTrackerData = async () => {
    setTrackerLoading(true);
    try {
      const [appsRes, sumRes] = await Promise.all([
        api.get('/marketplace/applications'),
        api.get('/marketplace/tracker/summary')
      ]);
      setApplications(appsRes.data || []);
      setTrackerSummary(sumRes.data || null);
    } catch (err) {
      console.error("Error fetching tracker data:", err);
    } finally {
      setTrackerLoading(false);
    }
  };

  const fetchCompanies = async () => {
    setCompaniesLoading(true);
    try {
      const res = await api.get('/marketplace/companies');
      setCompanies(res.data || []);
    } catch (err) {
      console.error("Error fetching companies:", err);
    } finally {
      setCompaniesLoading(false);
    }
  };

  const fetchAlerts = async () => {
    setAlertsLoading(true);
    try {
      const res = await api.get('/marketplace/alerts');
      setAlerts(res.data || []);
    } catch (err) {
      console.error("Error fetching alerts:", err);
    } finally {
      setAlertsLoading(false);
    }
  };

  const fetchSavedJobsList = async () => {
    try {
      const res = await api.get('/jobs/saved');
      setBrowseJobs(res.data || []);
    } catch (err) {
      console.error("Error fetching saved jobs:", err);
    }
  };

  // Actions
  const handleSave = async (jobId) => {
    try {
      const res = await api.post(`/jobs/${jobId}/save`);
      if (res.data.saved) {
        setSavedJobs(prev => [...prev, jobId]);
      } else {
        setSavedJobs(prev => prev.filter(id => id !== jobId));
      }
    } catch (err) {
      console.error(err);
    }
  };

  const handleApplySuccess = (jobId) => {
    setAppliedJobIds(prev => [...prev, jobId]);
    fetchTrackerData();
  };

  const handleUpdateAppStatus = async (appId, newStatus) => {
    try {
      await api.put(`/marketplace/applications/${appId}`, { status: newStatus });
      setApplications(prev => prev.map(a => a.application_id === appId ? { ...a, status: newStatus } : a));
      if (trackerSummary) {
        fetchTrackerData();
      }
    } catch (err) {
      console.error("Error updating application status:", err);
    }
  };

  const handleSaveAppNotes = async (appId) => {
    try {
      await api.put(`/marketplace/applications/${appId}`, {
        next_step: editNextStep,
        notes: editNotes
      });
      setApplications(prev => prev.map(a => a.application_id === appId ? { ...a, next_step: editNextStep, notes: editNotes } : a));
      setEditingAppId(null);
    } catch (err) {
      console.error("Error updating notes:", err);
    }
  };

  const handleCreateAlert = async (e) => {
    e.preventDefault();
    if (!newAlert.keywords) return;
    try {
      await api.post('/marketplace/alerts', {
        keywords: newAlert.keywords,
        location: newAlert.location || null,
        work_mode: newAlert.work_mode !== 'Any' ? newAlert.work_mode : null,
        job_type: newAlert.job_type !== 'Any' ? newAlert.job_type : null,
        min_salary: newAlert.min_salary ? parseInt(newAlert.min_salary) : null,
        frequency: newAlert.frequency
      });
      setShowAlertModal(false);
      setNewAlert({ keywords: '', location: '', work_mode: 'Any', job_type: 'Full Time', min_salary: '', frequency: 'Daily' });
      fetchAlerts();
    } catch (err) {
      console.error("Error creating alert:", err);
    }
  };

  const handleDeleteAlert = async (alertId) => {
    try {
      await api.delete(`/marketplace/alerts/${alertId}`);
      setAlerts(prev => prev.filter(a => a.id !== alertId));
    } catch (err) {
      console.error("Error deleting alert:", err);
    }
  };

  // Kanban Columns Definition
  const KANBAN_STAGES = [
    { id: 'Saved', label: 'Saved', color: 'border-slate-700 bg-slate-900/40 text-slate-300' },
    { id: 'Applied', label: 'Applied', color: 'border-blue-900/50 bg-blue-950/20 text-blue-300' },
    { id: 'Assessment', label: 'Online Assessment', color: 'border-purple-900/50 bg-purple-950/20 text-purple-300' },
    { id: 'Interview', label: 'Interview Scheduled', color: 'border-amber-900/50 bg-amber-950/20 text-amber-300' },
    { id: 'Offer', label: 'Job Offer', color: 'border-emerald-900/50 bg-emerald-950/20 text-emerald-300' },
    { id: 'Rejected', label: 'Archived / Passed', color: 'border-rose-900/50 bg-rose-950/20 text-rose-300' }
  ];

  return (
    <div className="space-y-6 pb-12">
      
      {/* Top Header & Breadcrumb */}
      <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-4">
        <div>
          <button
            onClick={() => setActiveTab('dashboard')}
            className="inline-flex items-center gap-2 px-3 py-1.5 rounded-xl text-xs font-bold text-slate-400 hover:text-white bg-slate-900 hover:bg-slate-800 border border-slate-800 transition-all group mb-2"
          >
            <ArrowLeft className="w-3.5 h-3.5 group-hover:-translate-x-0.5 transition-transform" />
            Back to Dashboard
          </button>
          <h1 className="text-2xl sm:text-3xl font-black text-white flex items-center gap-2.5">
            <Briefcase className="w-7 h-7 text-blue-400" />
            Job Opportunity & Application Marketplace
          </h1>
          <p className="text-xs text-slate-400">
            Explainable AI job recommendations, application Kanban pipeline, company directories, and personalized alerts
          </p>
        </div>

        {/* Global Tracker Snapshot */}
        <div className="flex items-center gap-2 bg-slate-900/80 p-2 rounded-2xl border border-slate-800">
          <button
            onClick={() => setSubTab('tracker')}
            className={`px-3 py-1.5 rounded-xl text-xs font-bold flex items-center gap-1.5 transition-all ${
              subTab === 'tracker' ? 'bg-blue-600 text-white' : 'text-slate-300 hover:bg-slate-800'
            }`}
          >
            <Kanban className="w-4 h-4 text-indigo-400" />
            <span>Applications ({applications.length})</span>
          </button>
          <button
            onClick={() => setSubTab('saved')}
            className={`px-3 py-1.5 rounded-xl text-xs font-bold flex items-center gap-1.5 transition-all ${
              subTab === 'saved' ? 'bg-blue-600 text-white' : 'text-slate-300 hover:bg-slate-800'
            }`}
          >
            <Bookmark className="w-4 h-4 text-amber-400" />
            <span>Saved ({savedJobs.length})</span>
          </button>
        </div>
      </div>

      {/* Sub-Navigation Tabs */}
      <div className="flex items-center gap-1.5 overflow-x-auto pb-1 border-b border-slate-800/80">
        <button
          onClick={() => setSubTab('recommended')}
          className={`px-4 py-2 rounded-xl text-xs font-bold flex items-center gap-2 transition-all whitespace-nowrap ${
            subTab === 'recommended'
              ? 'bg-blue-600 text-white shadow-lg shadow-blue-600/25'
              : 'text-slate-400 hover:text-slate-200 hover:bg-slate-900'
          }`}
        >
          <Sparkles className="w-3.5 h-3.5" />
          AI Recommendations ({recommendedJobs.length})
        </button>

        <button
          onClick={() => setSubTab('browse')}
          className={`px-4 py-2 rounded-xl text-xs font-bold flex items-center gap-2 transition-all whitespace-nowrap ${
            subTab === 'browse'
              ? 'bg-blue-600 text-white shadow-lg shadow-blue-600/25'
              : 'text-slate-400 hover:text-slate-200 hover:bg-slate-900'
          }`}
        >
          <Search className="w-3.5 h-3.5" />
          Explore All Openings
        </button>

        <button
          onClick={() => setSubTab('tracker')}
          className={`px-4 py-2 rounded-xl text-xs font-bold flex items-center gap-2 transition-all whitespace-nowrap ${
            subTab === 'tracker'
              ? 'bg-blue-600 text-white shadow-lg shadow-blue-600/25'
              : 'text-slate-400 hover:text-slate-200 hover:bg-slate-900'
          }`}
        >
          <Kanban className="w-3.5 h-3.5" />
          Application Tracker (Kanban)
          {applications.length > 0 && (
            <span className="px-1.5 py-0.5 rounded-full text-[10px] bg-blue-900 text-blue-200">
              {applications.length}
            </span>
          )}
        </button>

        <button
          onClick={() => setSubTab('companies')}
          className={`px-4 py-2 rounded-xl text-xs font-bold flex items-center gap-2 transition-all whitespace-nowrap ${
            subTab === 'companies'
              ? 'bg-blue-600 text-white shadow-lg shadow-blue-600/25'
              : 'text-slate-400 hover:text-slate-200 hover:bg-slate-900'
          }`}
        >
          <Building2 className="w-3.5 h-3.5" />
          Company Directory
        </button>

        <button
          onClick={() => setSubTab('alerts')}
          className={`px-4 py-2 rounded-xl text-xs font-bold flex items-center gap-2 transition-all whitespace-nowrap ${
            subTab === 'alerts'
              ? 'bg-blue-600 text-white shadow-lg shadow-blue-600/25'
              : 'text-slate-400 hover:text-slate-200 hover:bg-slate-900'
          }`}
        >
          <Bell className="w-3.5 h-3.5" />
          Job Alerts
          {alerts.length > 0 && (
            <span className="px-1.5 py-0.5 rounded-full text-[10px] bg-amber-900/60 text-amber-200">
              {alerts.length}
            </span>
          )}
        </button>
      </div>

      {/* ─────────────────────────────────────────────────────────────
          SUBTAB 1: AI RECOMMENDATIONS
      ───────────────────────────────────────────────────────────── */}
      {subTab === 'recommended' && (
        <div className="space-y-6">
          <div className="glass-panel p-5 bg-gradient-to-r from-blue-950/30 via-slate-900 to-indigo-950/30 border border-slate-800 flex flex-col sm:flex-row items-start sm:items-center justify-between gap-4">
            <div className="space-y-1">
              <h2 className="text-base font-bold text-white flex items-center gap-2">
                <Sparkles className="w-4 h-4 text-blue-400" />
                Ranked by 6-Dimension Explainable Compatibility
              </h2>
              <p className="text-xs text-slate-400">
                Sorted by highest technical overlap (40%), education match (15%), experience (15%), and semantic distance.
              </p>
            </div>
            <button
              onClick={() => setSubTab('browse')}
              className="px-4 py-2 rounded-xl text-xs font-bold bg-slate-900 hover:bg-slate-800 text-slate-300 border border-slate-700 transition-all shrink-0"
            >
              Browse All Jobs with Filters →
            </button>
          </div>

          {loading ? (
            <div className="text-center py-16 space-y-3">
              <div className="w-10 h-10 border-4 border-blue-500 border-t-transparent rounded-full animate-spin mx-auto" />
              <p className="text-xs font-semibold text-slate-400">Ranking jobs using Scikit-Learn TF-IDF engine...</p>
            </div>
          ) : recommendedJobs.length === 0 ? (
            <div className="glass-panel p-12 text-center text-slate-400 space-y-2">
              <p className="text-base font-semibold text-white">No job recommendations found.</p>
              <p className="text-xs">Update your skills in Profile to unlock personalized recommendations.</p>
            </div>
          ) : (
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
              {recommendedJobs.map((job) => (
                <JobCard
                  key={job.id}
                  job={job}
                  onInspect={(j) => setSelectedJob(j)}
                  onSave={handleSave}
                  onApply={(id) => {
                    const j = recommendedJobs.find(item => item.id === id);
                    if (j) setSelectedJob(j);
                  }}
                  isSaved={savedJobs.includes(job.id)}
                  isApplied={appliedJobIds.includes(job.id)}
                />
              ))}
            </div>
          )}
        </div>
      )}

      {/* ─────────────────────────────────────────────────────────────
          SUBTAB 2: BROWSE ALL OPENINGS (FULL FILTERS)
      ───────────────────────────────────────────────────────────── */}
      {(subTab === 'browse' || subTab === 'saved') && (
        <div className="space-y-6">
          {/* Filter Bar */}
          <div className="glass-panel p-5 space-y-4">
            <div className="flex flex-col sm:flex-row gap-3">
              <div className="relative flex-1">
                <Search className="w-4 h-4 text-slate-400 absolute left-3.5 top-3.5" />
                <input
                  type="text"
                  value={search}
                  onChange={(e) => setSearch(e.target.value)}
                  placeholder="Search by job title, company, or required skill (e.g. Python, Docker, React)..."
                  className="w-full bg-slate-950 text-xs text-white pl-10 pr-4 py-3 rounded-xl border border-slate-800 focus:outline-none focus:border-blue-500"
                />
              </div>

              {/* Category Dropdown */}
              <select
                value={selectedCategory}
                onChange={(e) => setSelectedCategory(e.target.value)}
                className="bg-slate-950 text-xs text-slate-200 px-3 py-2.5 rounded-xl border border-slate-800 focus:outline-none focus:border-blue-500"
              >
                <option value="All">All Categories</option>
                {categories.map((c) => (
                  <option key={c} value={c}>{c}</option>
                ))}
              </select>

              {/* Sort By Dropdown */}
              <select
                value={sortBy}
                onChange={(e) => setSortBy(e.target.value)}
                className="bg-slate-950 text-xs text-slate-200 px-3 py-2.5 rounded-xl border border-slate-800 focus:outline-none focus:border-blue-500"
              >
                <option value="newest">Sort: Newest First</option>
                <option value="salary">Sort: Highest Salary</option>
                <option value="experience">Sort: Lowest Experience</option>
              </select>
            </div>

            {/* Pills: Work Mode & Job Type */}
            <div className="flex flex-wrap items-center justify-between gap-3 pt-2 border-t border-slate-800/80">
              <div className="flex items-center gap-2 flex-wrap">
                <span className="text-[11px] font-bold text-slate-400 uppercase tracking-wider">Work Mode:</span>
                {['All', 'Remote', 'Hybrid', 'On-site'].map((mode) => (
                  <button
                    key={mode}
                    onClick={() => setWorkMode(mode)}
                    className={`px-2.5 py-1 rounded-lg text-xs font-medium transition-all ${
                      workMode === mode
                        ? 'bg-blue-600 text-white shadow-md shadow-blue-600/20'
                        : 'bg-slate-950 text-slate-400 hover:bg-slate-900 border border-slate-800'
                    }`}
                  >
                    {mode}
                  </button>
                ))}
              </div>

              <div className="flex items-center gap-2 flex-wrap">
                <span className="text-[11px] font-bold text-slate-400 uppercase tracking-wider">Job Type:</span>
                {['All', 'Full Time', 'Internship', 'Contract'].map((type) => (
                  <button
                    key={type}
                    onClick={() => setJobType(type)}
                    className={`px-2.5 py-1 rounded-lg text-xs font-medium transition-all ${
                      jobType === type
                        ? 'bg-blue-600 text-white shadow-md shadow-blue-600/20'
                        : 'bg-slate-950 text-slate-400 hover:bg-slate-900 border border-slate-800'
                    }`}
                  >
                    {type}
                  </button>
                ))}
              </div>
            </div>
          </div>

          {/* Results Grid */}
          {browseJobs.length === 0 ? (
            <div className="glass-panel p-12 text-center text-slate-400 space-y-2">
              <p className="text-base font-semibold text-white">No jobs matched your filter criteria.</p>
              <p className="text-xs">Try searching for broader keywords or resetting category filters.</p>
            </div>
          ) : (
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
              {browseJobs.map((job) => (
                <JobCard
                  key={job.id}
                  job={job}
                  onInspect={(j) => setSelectedJob(j)}
                  onSave={handleSave}
                  onApply={(id) => {
                    const j = browseJobs.find(item => item.id === id);
                    if (j) setSelectedJob(j);
                  }}
                  isSaved={savedJobs.includes(job.id)}
                  isApplied={appliedJobIds.includes(job.id)}
                />
              ))}
            </div>
          )}
        </div>
      )}

      {/* ─────────────────────────────────────────────────────────────
          SUBTAB 3: APPLICATION TRACKER (KANBAN BOARD)
      ───────────────────────────────────────────────────────────── */}
      {subTab === 'tracker' && (
        <div className="space-y-6">
          {/* Summary Metric Counters */}
          {trackerSummary && (
            <div className="grid grid-cols-2 sm:grid-cols-4 lg:grid-cols-7 gap-2.5">
              <div className="p-3 rounded-xl bg-slate-900 border border-slate-800 text-center">
                <div className="text-[10px] uppercase font-bold text-slate-400">Total Active</div>
                <div className="text-xl font-black text-white mt-0.5">{trackerSummary.total}</div>
              </div>
              <div className="p-3 rounded-xl bg-slate-900 border border-slate-800 text-center">
                <div className="text-[10px] uppercase font-bold text-slate-400">Saved</div>
                <div className="text-xl font-black text-slate-300 mt-0.5">{trackerSummary.saved}</div>
              </div>
              <div className="p-3 rounded-xl bg-slate-900 border border-slate-800 text-center">
                <div className="text-[10px] uppercase font-bold text-blue-400">Applied</div>
                <div className="text-xl font-black text-blue-400 mt-0.5">{trackerSummary.applied}</div>
              </div>
              <div className="p-3 rounded-xl bg-slate-900 border border-slate-800 text-center">
                <div className="text-[10px] uppercase font-bold text-purple-400">Assessment</div>
                <div className="text-xl font-black text-purple-400 mt-0.5">{trackerSummary.assessment}</div>
              </div>
              <div className="p-3 rounded-xl bg-slate-900 border border-slate-800 text-center">
                <div className="text-[10px] uppercase font-bold text-amber-400">Interview</div>
                <div className="text-xl font-black text-amber-400 mt-0.5">{trackerSummary.interview}</div>
              </div>
              <div className="p-3 rounded-xl bg-slate-900 border border-slate-800 text-center">
                <div className="text-[10px] uppercase font-bold text-emerald-400">Offer</div>
                <div className="text-xl font-black text-emerald-400 mt-0.5">{trackerSummary.offer}</div>
              </div>
              <div className="p-3 rounded-xl bg-slate-900 border border-slate-800 text-center">
                <div className="text-[10px] uppercase font-bold text-rose-400">Passed</div>
                <div className="text-xl font-black text-rose-400 mt-0.5">{trackerSummary.rejected}</div>
              </div>
            </div>
          )}

          {/* Kanban Columns */}
          {trackerLoading ? (
            <div className="text-center py-16 space-y-3">
              <div className="w-10 h-10 border-4 border-blue-500 border-t-transparent rounded-full animate-spin mx-auto" />
              <p className="text-xs font-semibold text-slate-400">Loading your Kanban pipeline...</p>
            </div>
          ) : (
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 xl:grid-cols-6 gap-3.5 items-start">
              {KANBAN_STAGES.map((col) => {
                const colApps = applications.filter(a => a.status.toLowerCase() === col.id.toLowerCase());
                return (
                  <div key={col.id} className="glass-panel p-3.5 rounded-2xl border border-slate-800/80 space-y-3 bg-slate-900/40">
                    <div className="flex items-center justify-between pb-2 border-b border-slate-800">
                      <div className="flex items-center gap-1.5">
                        <span className={`w-2.5 h-2.5 rounded-full ${col.id === 'Offer' ? 'bg-emerald-400' : col.id === 'Interview' ? 'bg-amber-400' : col.id === 'Assessment' ? 'bg-purple-400' : col.id === 'Applied' ? 'bg-blue-400' : 'bg-slate-400'}`} />
                        <h3 className="font-bold text-xs text-white uppercase tracking-wider">{col.label}</h3>
                      </div>
                      <span className="px-2 py-0.5 rounded-full text-[10px] font-extrabold bg-slate-800 text-slate-300">
                        {colApps.length}
                      </span>
                    </div>

                    <div className="space-y-2.5 min-h-[140px]">
                      {colApps.length === 0 ? (
                        <div className="text-center py-8 text-slate-500 text-[11px] italic">
                          No applications
                        </div>
                      ) : (
                        colApps.map((ap) => (
                          <div
                            key={ap.application_id}
                            className="p-3 rounded-xl bg-slate-950 border border-slate-800/90 shadow-md hover:border-slate-700 transition-all space-y-2"
                          >
                            <div className="space-y-0.5">
                              <h4 className="text-xs font-bold text-white line-clamp-1">{ap.job_title}</h4>
                              <div className="flex items-center gap-1 text-[11px] text-slate-400 font-medium">
                                <Building2 className="w-3 h-3 text-slate-500" />
                                <span className="line-clamp-1">{ap.company_name}</span>
                              </div>
                            </div>

                            <div className="flex items-center justify-between text-[10px] text-slate-400">
                              <span>{ap.work_mode}</span>
                              {ap.salary_max > 0 && (
                                <span className="text-emerald-400 font-semibold">
                                  ₹{(ap.salary_min / 100000).toFixed(0)}-{(ap.salary_max / 100000).toFixed(0)}L
                                </span>
                              )}
                            </div>

                            {/* Next Step Banner */}
                            {ap.next_step && (
                              <div className="p-1.5 rounded-lg bg-blue-950/40 border border-blue-900/40 text-[10px] text-blue-300 font-medium leading-tight">
                                📅 {ap.next_step}
                              </div>
                            )}

                            {/* Notes / Actions */}
                            {editingAppId === ap.application_id ? (
                              <div className="space-y-1.5 pt-1">
                                <input
                                  type="text"
                                  value={editNextStep}
                                  onChange={(e) => setEditNextStep(e.target.value)}
                                  placeholder="Next deadline/step..."
                                  className="w-full bg-slate-900 text-[10px] text-white p-1.5 rounded-lg border border-slate-700"
                                />
                                <textarea
                                  value={editNotes}
                                  onChange={(e) => setEditNotes(e.target.value)}
                                  placeholder="Personal interview notes..."
                                  rows={2}
                                  className="w-full bg-slate-900 text-[10px] text-white p-1.5 rounded-lg border border-slate-700"
                                />
                                <div className="flex justify-end gap-1.5">
                                  <button
                                    onClick={() => setEditingAppId(null)}
                                    className="px-2 py-0.5 rounded text-[10px] text-slate-400"
                                  >
                                    Cancel
                                  </button>
                                  <button
                                    onClick={() => handleSaveAppNotes(ap.application_id)}
                                    className="px-2.5 py-0.5 rounded bg-blue-600 text-[10px] font-bold text-white flex items-center gap-1"
                                  >
                                    <Save className="w-2.5 h-2.5" /> Save
                                  </button>
                                </div>
                              </div>
                            ) : (
                              <div className="flex items-center justify-between pt-1 border-t border-slate-900 text-[10px]">
                                <button
                                  onClick={() => {
                                    setEditingAppId(ap.application_id);
                                    setEditNextStep(ap.next_step || '');
                                    setEditNotes(ap.notes || '');
                                  }}
                                  className="text-slate-400 hover:text-white flex items-center gap-1"
                                >
                                  <Edit3 className="w-2.5 h-2.5" /> Note
                                </button>

                                {/* Move Stage Selector */}
                                <select
                                  value={ap.status}
                                  onChange={(e) => handleUpdateAppStatus(ap.application_id, e.target.value)}
                                  className="bg-slate-900 text-[10px] text-slate-300 rounded px-1.5 py-0.5 border border-slate-800"
                                >
                                  {KANBAN_STAGES.map((s) => (
                                    <option key={s.id} value={s.id}>{s.label}</option>
                                  ))}
                                </select>
                              </div>
                            )}
                          </div>
                        ))
                      )}
                    </div>
                  </div>
                );
              })}
            </div>
          )}
        </div>
      )}

      {/* ─────────────────────────────────────────────────────────────
          SUBTAB 4: COMPANY DIRECTORY
      ───────────────────────────────────────────────────────────── */}
      {subTab === 'companies' && (
        <div className="space-y-6">
          <div className="glass-panel p-5 border border-slate-800 flex flex-col sm:flex-row items-start sm:items-center justify-between gap-4">
            <div>
              <h2 className="text-base font-bold text-white flex items-center gap-2">
                <Building2 className="w-4 h-4 text-blue-400" />
                Verified Tech Employers & Active Openings
              </h2>
              <p className="text-xs text-slate-400">
                Browse companies actively hiring engineering and AI candidates on AI CareerGuide.
              </p>
            </div>
          </div>

          {companiesLoading ? (
            <div className="text-center py-16 space-y-3">
              <div className="w-10 h-10 border-4 border-blue-500 border-t-transparent rounded-full animate-spin mx-auto" />
              <p className="text-xs font-semibold text-slate-400">Loading verified employers...</p>
            </div>
          ) : (
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
              {companies.map((comp) => (
                <div
                  key={comp.id}
                  className="glass-card p-5 space-y-4 hover:border-slate-700 transition-all flex flex-col justify-between"
                >
                  <div className="space-y-3">
                    <div className="flex items-start justify-between gap-3">
                      <div className="flex items-center gap-3">
                        <div className="w-12 h-12 rounded-xl bg-slate-800 border border-slate-700 flex items-center justify-center font-bold text-blue-400 text-lg">
                          {comp.name.charAt(0)}
                        </div>
                        <div>
                          <div className="flex items-center gap-1.5">
                            <h3 className="font-bold text-base text-white">{comp.name}</h3>
                            {comp.is_verified && (
                              <span title="Verified Employer" className="text-blue-400">
                                <CheckCircle2 className="w-4 h-4 inline" />
                              </span>
                            )}
                          </div>
                          <p className="text-xs text-slate-400">{comp.industry}</p>
                        </div>
                      </div>

                      <span className="px-2.5 py-1 rounded-full text-xs font-bold bg-blue-950/80 text-blue-300 border border-blue-800/60">
                        {comp.active_jobs} {comp.active_jobs === 1 ? 'Job' : 'Jobs'}
                      </span>
                    </div>

                    <p className="text-xs text-slate-300 leading-relaxed line-clamp-2">
                      {comp.description || 'Pioneering innovative solutions and scaling engineering architecture.'}
                    </p>

                    <div className="flex flex-wrap items-center gap-2 text-[11px] text-slate-400">
                      <span className="flex items-center gap-1">
                        <MapPin className="w-3 h-3 text-slate-500" /> {comp.location || 'Bengaluru, India'}
                      </span>
                      <span>•</span>
                      <span>{comp.size || '50-200'} Employees</span>
                    </div>
                  </div>

                  <div className="pt-3 border-t border-slate-800/80 flex items-center justify-between">
                    {comp.website ? (
                      <a
                        href={comp.website}
                        target="_blank"
                        rel="noreferrer"
                        className="text-xs text-slate-400 hover:text-white flex items-center gap-1 font-medium"
                      >
                        <span>Website</span>
                        <ExternalLink className="w-3 h-3" />
                      </a>
                    ) : <span />}

                    <button
                      onClick={() => {
                        setSearch(comp.name);
                        setSubTab('browse');
                      }}
                      className="px-3.5 py-1.5 rounded-xl text-xs font-bold bg-blue-600 hover:bg-blue-500 text-white shadow-md shadow-blue-600/20"
                    >
                      View Openings →
                    </button>
                  </div>
                </div>
              ))}
            </div>
          )}
        </div>
      )}

      {/* ─────────────────────────────────────────────────────────────
          SUBTAB 5: JOB ALERTS
      ───────────────────────────────────────────────────────────── */}
      {subTab === 'alerts' && (
        <div className="space-y-6">
          <div className="glass-panel p-5 border border-slate-800 flex flex-col sm:flex-row items-start sm:items-center justify-between gap-4">
            <div>
              <h2 className="text-base font-bold text-white flex items-center gap-2">
                <Bell className="w-4 h-4 text-amber-400" />
                Custom Job Alert Notifications
              </h2>
              <p className="text-xs text-slate-400">
                Receive instant notifications when new jobs matching your target keywords and salary expectations are posted.
              </p>
            </div>
            <button
              onClick={() => setShowAlertModal(true)}
              className="px-4 py-2 rounded-xl text-xs font-bold bg-blue-600 hover:bg-blue-500 text-white flex items-center gap-1.5 shadow-lg shadow-blue-500/20 shrink-0"
            >
              <Plus className="w-3.5 h-3.5" />
              Create Job Alert
            </button>
          </div>

          {alertsLoading ? (
            <div className="text-center py-16 space-y-3">
              <div className="w-10 h-10 border-4 border-amber-500 border-t-transparent rounded-full animate-spin mx-auto" />
              <p className="text-xs font-semibold text-slate-400">Loading your active job alerts...</p>
            </div>
          ) : alerts.length === 0 ? (
            <div className="glass-panel p-12 text-center text-slate-400 space-y-3">
              <p className="text-base font-semibold text-white">No active job alerts configured.</p>
              <p className="text-xs max-w-sm mx-auto">
                Set up alerts for roles like "Machine Learning Engineer" or "FastAPI Developer" to get notified as soon as positions open.
              </p>
              <button
                onClick={() => setShowAlertModal(true)}
                className="px-4 py-2 rounded-xl text-xs font-bold bg-blue-600 text-white"
              >
                Create Alert Now
              </button>
            </div>
          ) : (
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
              {alerts.map((al) => (
                <div
                  key={al.id}
                  className="glass-card p-5 space-y-3 flex flex-col justify-between"
                >
                  <div className="space-y-2">
                    <div className="flex items-start justify-between gap-2">
                      <h3 className="font-bold text-sm text-white flex items-center gap-1.5">
                        <Bell className="w-3.5 h-3.5 text-blue-400" />
                        {al.keywords}
                      </h3>
                      <span className="px-2 py-0.5 rounded-md text-[10px] font-bold bg-amber-950 text-amber-300 border border-amber-800/60">
                        {al.frequency}
                      </span>
                    </div>

                    <div className="space-y-1 text-xs text-slate-400">
                      {al.location && <div>📍 Location: <span className="text-slate-200">{al.location}</span></div>}
                      {al.work_mode && al.work_mode !== 'Any' && <div>💼 Work Mode: <span className="text-slate-200">{al.work_mode}</span></div>}
                      {al.min_salary > 0 && (
                        <div>💰 Min Salary: <span className="text-emerald-400 font-semibold">₹{(al.min_salary / 100000).toFixed(1)} LPA</span></div>
                      )}
                    </div>
                  </div>

                  <div className="pt-3 border-t border-slate-800 flex items-center justify-between text-xs">
                    <button
                      onClick={() => {
                        setSearch(al.keywords);
                        setSubTab('browse');
                      }}
                      className="text-blue-400 hover:text-blue-300 font-semibold"
                    >
                      Run Search →
                    </button>
                    <button
                      onClick={() => handleDeleteAlert(al.id)}
                      className="text-slate-500 hover:text-rose-400 p-1.5 rounded-lg transition-colors"
                      title="Delete Alert"
                    >
                      <Trash2 className="w-3.5 h-3.5" />
                    </button>
                  </div>
                </div>
              ))}
            </div>
          )}
        </div>
      )}

      {/* CREATE ALERT MODAL */}
      {showAlertModal && (
        <div className="fixed inset-0 z-50 flex items-center justify-center p-4 bg-slate-950/80 backdrop-blur-md animate-fadeIn">
          <div className="w-full max-w-md bg-slate-900 border border-slate-800 rounded-2xl shadow-2xl p-6 space-y-4">
            <div className="flex items-center justify-between border-b border-slate-800 pb-3">
              <h3 className="font-bold text-base text-white flex items-center gap-2">
                <Bell className="w-4 h-4 text-blue-400" />
                Create New Job Alert
              </h3>
              <button onClick={() => setShowAlertModal(false)} className="text-slate-400 hover:text-white">
                <X className="w-4 h-4" />
              </button>
            </div>

            <form onSubmit={handleCreateAlert} className="space-y-3.5 text-xs">
              <div className="space-y-1">
                <label className="text-slate-300 font-semibold">Keywords / Target Title *</label>
                <input
                  type="text"
                  required
                  value={newAlert.keywords}
                  onChange={(e) => setNewAlert({ ...newAlert, keywords: e.target.value })}
                  placeholder="e.g. Python Developer, Machine Learning, React"
                  className="w-full bg-slate-950 text-white px-3 py-2 rounded-xl border border-slate-800"
                />
              </div>

              <div className="space-y-1">
                <label className="text-slate-300 font-semibold">Preferred Location</label>
                <input
                  type="text"
                  value={newAlert.location}
                  onChange={(e) => setNewAlert({ ...newAlert, location: e.target.value })}
                  placeholder="e.g. Bengaluru, Remote, Hyderabad"
                  className="w-full bg-slate-950 text-white px-3 py-2 rounded-xl border border-slate-800"
                />
              </div>

              <div className="grid grid-cols-2 gap-3">
                <div className="space-y-1">
                  <label className="text-slate-300 font-semibold">Work Mode</label>
                  <select
                    value={newAlert.work_mode}
                    onChange={(e) => setNewAlert({ ...newAlert, work_mode: e.target.value })}
                    className="w-full bg-slate-950 text-white px-3 py-2 rounded-xl border border-slate-800"
                  >
                    <option value="Any">Any Mode</option>
                    <option value="Remote">Remote</option>
                    <option value="Hybrid">Hybrid</option>
                    <option value="On-site">On-site</option>
                  </select>
                </div>

                <div className="space-y-1">
                  <label className="text-slate-300 font-semibold">Alert Frequency</label>
                  <select
                    value={newAlert.frequency}
                    onChange={(e) => setNewAlert({ ...newAlert, frequency: e.target.value })}
                    className="w-full bg-slate-950 text-white px-3 py-2 rounded-xl border border-slate-800"
                  >
                    <option value="Daily">Daily</option>
                    <option value="Weekly">Weekly</option>
                  </select>
                </div>
              </div>

              <div className="space-y-1">
                <label className="text-slate-300 font-semibold">Minimum Annual Salary (INR)</label>
                <input
                  type="number"
                  value={newAlert.min_salary}
                  onChange={(e) => setNewAlert({ ...newAlert, min_salary: e.target.value })}
                  placeholder="e.g. 1000000"
                  className="w-full bg-slate-950 text-white px-3 py-2 rounded-xl border border-slate-800"
                />
              </div>

              <div className="pt-2 flex justify-end gap-2">
                <button
                  type="button"
                  onClick={() => setShowAlertModal(false)}
                  className="px-4 py-2 rounded-xl text-slate-400 hover:text-white"
                >
                  Cancel
                </button>
                <button
                  type="submit"
                  className="px-5 py-2 rounded-xl font-bold bg-blue-600 hover:bg-blue-500 text-white shadow-lg shadow-blue-500/20"
                >
                  Save Alert
                </button>
              </div>
            </form>
          </div>
        </div>
      )}

      {/* EXPLAINABILITY & DETAIL MODAL */}
      {selectedJob && (
        <ExplainabilityModal
          job={selectedJob}
          onClose={() => setSelectedJob(null)}
          onApply={handleApplySuccess}
          isApplied={appliedJobIds.includes(selectedJob.id)}
        />
      )}

    </div>
  );
};
