import React, { useState, useEffect } from 'react';
import api from '../services/api';
import { Shield, Plus, Trash2, Users, Briefcase, Building2, FileCheck, ArrowLeft } from 'lucide-react';

export const AdminPage = ({ setActiveTab }) => {
  const [stats, setStats] = useState(null);
  const [jobs, setJobs] = useState([]);
  const [loading, setLoading] = useState(true);
  const [showAddForm, setShowAddForm] = useState(false);
  const [newJob, setNewJob] = useState({
    title: '', company_name: '', category: 'Software Development', location: 'Remote', work_mode: 'Remote',
    salary_min: 80000, salary_max: 110000, min_experience: 0, degree_req: 'B.Tech', job_desc: '', required_skills: 'Python, SQL, Git'
  });

  useEffect(() => {
    fetchAdminData();
  }, []);

  const fetchAdminData = async () => {
    try {
      const statsRes = await api.get('/admin/stats');
      setStats(statsRes.data);
      const jobsRes = await api.get('/jobs');
      setJobs(jobsRes.data);
    } catch (err) {
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  const handleCreateJob = async (e) => {
    e.preventDefault();
    try {
      const reqSkillsArr = newJob.required_skills.split(',').map(s => s.strip ? s.strip() : s.trim());
      await api.post('/admin/jobs', {
        ...newJob,
        required_skills: reqSkillsArr
      });
      alert('Job posting created successfully!');
      setShowAddForm(false);
      fetchAdminData();
    } catch (err) {
      alert('Failed to create job posting.');
    }
  };

  const handleDeleteJob = async (id) => {
    if (!window.confirm('Are you sure you want to delete this job posting?')) return;
    try {
      await api.delete(`/admin/jobs/${id}`);
      fetchAdminData();
    } catch (err) {
      alert('Failed to delete job.');
    }
  };

  if (loading) return <div className="text-center py-12 text-slate-400">Loading admin panel...</div>;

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
      
      {/* Header */}
      <div className="glass-panel p-6 flex flex-col sm:flex-row sm:items-center justify-between gap-4">
        <div>
          <div className="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-rose-950/80 border border-rose-800/60 text-rose-300 text-xs font-semibold uppercase mb-2">
            <Shield className="w-3.5 h-3.5 text-rose-400" /> Administrative Controls
          </div>
          <h1 className="text-3xl font-black text-white">System Admin Dashboard</h1>
          <p className="text-xs text-slate-400 mt-1">Manage platform jobs, companies, user registrations, and recommendation analytics.</p>
        </div>

        <button
          onClick={() => setShowAddForm(!showAddForm)}
          className="px-5 py-2.5 rounded-xl text-xs font-bold bg-blue-600 hover:bg-blue-500 text-white flex items-center gap-1.5 shadow-lg shadow-blue-600/25 shrink-0"
        >
          <Plus className="w-4 h-4" /> Post New Job
        </button>
      </div>

      {/* Analytics Metric Cards */}
      <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
        <div className="glass-card p-4 space-y-1">
          <div className="text-xs font-medium text-slate-400 flex items-center gap-1">
            <Users className="w-3.5 h-3.5 text-blue-400" /> Total Users
          </div>
          <div className="text-2xl font-black text-white">{stats?.total_users || 0}</div>
        </div>

        <div className="glass-card p-4 space-y-1">
          <div className="text-xs font-medium text-slate-400 flex items-center gap-1">
            <Briefcase className="w-3.5 h-3.5 text-emerald-400" /> Active Job Postings
          </div>
          <div className="text-2xl font-black text-white">{stats?.total_jobs || 0}</div>
        </div>

        <div className="glass-card p-4 space-y-1">
          <div className="text-xs font-medium text-slate-400 flex items-center gap-1">
            <FileCheck className="w-3.5 h-3.5 text-purple-400" /> Applications Submitted
          </div>
          <div className="text-2xl font-black text-white">{stats?.total_applications || 0}</div>
        </div>

        <div className="glass-card p-4 space-y-1">
          <div className="text-xs font-medium text-slate-400 flex items-center gap-1">
            <Building2 className="w-3.5 h-3.5 text-amber-400" /> Partner Companies
          </div>
          <div className="text-2xl font-black text-white">{stats?.total_companies || 0}</div>
        </div>
      </div>

      {/* Create Job Form Modal/Collapse */}
      {showAddForm && (
        <form onSubmit={handleCreateJob} className="glass-panel p-6 space-y-4 animate-fadeIn">
          <h3 className="text-lg font-bold text-white">Create New Job Posting</h3>

          <div className="grid grid-cols-1 sm:grid-cols-2 gap-4 text-xs">
            <div>
              <label className="block text-slate-400 mb-1">Job Title</label>
              <input
                type="text"
                required
                value={newJob.title}
                onChange={e => setNewJob({ ...newJob, title: e.target.value })}
                className="w-full bg-slate-950 text-white p-3 rounded-xl border border-slate-800"
              />
            </div>

            <div>
              <label className="block text-slate-400 mb-1">Company Name</label>
              <input
                type="text"
                required
                value={newJob.company_name}
                onChange={e => setNewJob({ ...newJob, company_name: e.target.value })}
                className="w-full bg-slate-950 text-white p-3 rounded-xl border border-slate-800"
              />
            </div>

            <div>
              <label className="block text-slate-400 mb-1">Category</label>
              <select
                value={newJob.category}
                onChange={e => setNewJob({ ...newJob, category: e.target.value })}
                className="w-full bg-slate-950 text-white p-3 rounded-xl border border-slate-800"
              >
                <option value="Software Development">Software Development</option>
                <option value="AI/ML">AI/ML</option>
                <option value="Data Science">Data Science</option>
                <option value="Cloud & DevOps">Cloud & DevOps</option>
              </select>
            </div>

            <div>
              <label className="block text-slate-400 mb-1">Required Skills (comma separated)</label>
              <input
                type="text"
                required
                value={newJob.required_skills}
                onChange={e => setNewJob({ ...newJob, required_skills: e.target.value })}
                placeholder="Python, SQL, Flask, Git"
                className="w-full bg-slate-950 text-white p-3 rounded-xl border border-slate-800"
              />
            </div>
          </div>

          <div>
            <label className="block text-slate-400 text-xs mb-1">Job Description</label>
            <textarea
              rows={3}
              required
              value={newJob.job_desc}
              onChange={e => setNewJob({ ...newJob, job_desc: e.target.value })}
              className="w-full bg-slate-950 text-xs text-white p-3 rounded-xl border border-slate-800"
            />
          </div>

          <div className="flex justify-end gap-2">
            <button
              type="button"
              onClick={() => setShowAddForm(false)}
              className="px-4 py-2 rounded-xl text-xs font-semibold text-slate-400 hover:bg-slate-900"
            >
              Cancel
            </button>
            <button
              type="submit"
              className="px-6 py-2 rounded-xl text-xs font-bold bg-emerald-600 hover:bg-emerald-500 text-white"
            >
              Publish Job
            </button>
          </div>
        </form>
      )}

      {/* Existing Jobs Table */}
      <div className="glass-panel p-6 space-y-4">
        <h3 className="text-lg font-bold text-white">Active Job Database</h3>
        
        <div className="overflow-x-auto">
          <table className="w-full text-left text-xs">
            <thead className="bg-slate-950 text-slate-400 uppercase tracking-wider font-bold">
              <tr>
                <th className="p-3">Job Title</th>
                <th className="p-3">Company</th>
                <th className="p-3">Category</th>
                <th className="p-3">Location</th>
                <th className="p-3 text-right">Actions</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-slate-800/80">
              {jobs.map(job => (
                <tr key={job.id} className="hover:bg-slate-900/40 text-slate-200">
                  <td className="p-3 font-semibold text-white">{job.title}</td>
                  <td className="p-3 text-slate-400">{job.company_name}</td>
                  <td className="p-3">{job.category}</td>
                  <td className="p-3 text-slate-400">{job.location} ({job.work_mode})</td>
                  <td className="p-3 text-right">
                    <button
                      onClick={() => handleDeleteJob(job.id)}
                      className="p-1.5 rounded-lg bg-rose-950/60 text-rose-400 border border-rose-900 hover:bg-rose-900/80 transition-all"
                    >
                      <Trash2 className="w-3.5 h-3.5" />
                    </button>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>

    </div>
  );
};
