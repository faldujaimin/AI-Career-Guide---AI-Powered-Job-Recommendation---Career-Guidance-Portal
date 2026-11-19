import React, { useState, useEffect } from 'react';
import api from '../services/api';
import { User, Plus, X, Save, Sparkles, BookOpen, Code2, Briefcase, ArrowLeft } from 'lucide-react';

export const ProfilePage = ({ setActiveTab }) => {
  const [profile, setProfile] = useState(null);
  const [loading, setLoading] = useState(true);
  const [saving, setSaving] = useState(false);
  const [newSkill, setNewSkill] = useState('');
  const [newProject, setNewProject] = useState({ title: '', description: '', technologies: '', github_url: '' });

  useEffect(() => {
    fetchProfile();
  }, []);

  const fetchProfile = async () => {
    try {
      const res = await api.get('/profile');
      setProfile(res.data);
    } catch (err) {
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  const handleSaveProfile = async (e) => {
    e.preventDefault();
    setSaving(true);
    try {
      await api.put('/profile', {
        phone: profile.phone,
        location: profile.location,
        degree: profile.degree,
        branch: profile.branch,
        university: profile.university,
        grad_year: profile.grad_year,
        cgpa: profile.cgpa,
        experience_level: profile.experience_level,
        target_role: profile.target_role,
        bio: profile.bio,
        skills: profile.skills,
        interests: profile.interests
      });
      alert('Profile updated successfully!');
    } catch (err) {
      alert('Failed to update profile.');
    } finally {
      setSaving(false);
    }
  };

  const addSkill = () => {
    if (!newSkill.trim()) return;
    if (!profile.skills.includes(newSkill.trim())) {
      setProfile(prev => ({ ...prev, skills: [...prev.skills, newSkill.trim()] }));
    }
    setNewSkill('');
  };

  const removeSkill = (skillToRemove) => {
    setProfile(prev => ({ ...prev, skills: prev.skills.filter(s => s !== skillToRemove) }));
  };

  const handleAddProject = async (e) => {
    e.preventDefault();
    if (!newProject.title.trim()) return;
    try {
      await api.post('/profile/projects', newProject);
      fetchProfile();
      setNewProject({ title: '', description: '', technologies: '', github_url: '' });
    } catch (err) {
      alert('Failed to add project.');
    }
  };

  const handleDeleteProject = async (id) => {
    try {
      await api.delete(`/profile/projects/${id}`);
      fetchProfile();
    } catch (err) {
      alert('Failed to delete project.');
    }
  };

  if (loading) return <div className="text-center py-12 text-slate-400">Loading user profile...</div>;

  return (
    <div className="space-y-8 pb-12 max-w-4xl mx-auto">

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
          <Sparkles className="w-3.5 h-3.5 text-blue-400" /> Career Profile Setup
        </div>
        <h1 className="text-3xl font-black text-white">Manage Your Career Profile</h1>
        <p className="text-xs text-slate-400">Your profile information directly influences your AI job recommendations and readiness scores.</p>
      </div>

      <form onSubmit={handleSaveProfile} className="space-y-8">
        
        {/* Personal & Target Role */}
        <div className="glass-panel p-6 space-y-4">
          <h3 className="text-base font-bold text-white flex items-center gap-2">
            <User className="w-4 h-4 text-blue-400" /> Personal & Target Goal
          </h3>

          <div className="grid grid-cols-1 sm:grid-cols-2 gap-4 text-xs">
            <div>
              <label className="block text-slate-400 font-semibold mb-1">Target Career Goal</label>
              <select
                value={profile.target_role || 'Software Developer'}
                onChange={(e) => setProfile({ ...profile, target_role: e.target.value })}
                className="w-full bg-slate-950 text-white p-3 rounded-xl border border-slate-800 focus:outline-none focus:border-blue-500"
              >
                <option value="Machine Learning Engineer">Machine Learning Engineer</option>
                <option value="Software Developer">Software Developer</option>
                <option value="Backend Developer">Backend Developer</option>
                <option value="Python Developer">Python Developer</option>
                <option value="Data Scientist">Data Scientist</option>
                <option value="Data Analyst">Data Analyst</option>
                <option value="Frontend Developer">Frontend Developer</option>
                <option value="DevOps Engineer">DevOps Engineer</option>
              </select>
            </div>

            <div>
              <label className="block text-slate-400 font-semibold mb-1">Experience Level</label>
              <select
                value={profile.experience_level || 'Fresher'}
                onChange={(e) => setProfile({ ...profile, experience_level: e.target.value })}
                className="w-full bg-slate-950 text-white p-3 rounded-xl border border-slate-800 focus:outline-none focus:border-blue-500"
              >
                <option value="Fresher">Fresher (0-1 yrs)</option>
                <option value="Fresher with Internship">Fresher with Internship</option>
                <option value="Experienced (1-3 yrs)">Experienced (1-3 yrs)</option>
                <option value="Senior (3+ yrs)">Senior (3+ yrs)</option>
              </select>
            </div>

            <div>
              <label className="block text-slate-400 font-semibold mb-1">Location</label>
              <input
                type="text"
                value={profile.location || ''}
                onChange={(e) => setProfile({ ...profile, location: e.target.value })}
                placeholder="e.g. San Francisco, CA or Remote"
                className="w-full bg-slate-950 text-white p-3 rounded-xl border border-slate-800 focus:outline-none focus:border-blue-500"
              />
            </div>

            <div>
              <label className="block text-slate-400 font-semibold mb-1">Phone Number</label>
              <input
                type="text"
                value={profile.phone || ''}
                onChange={(e) => setProfile({ ...profile, phone: e.target.value })}
                placeholder="+1 555-0192"
                className="w-full bg-slate-950 text-white p-3 rounded-xl border border-slate-800 focus:outline-none focus:border-blue-500"
              />
            </div>
          </div>
        </div>

        {/* Education Details */}
        <div className="glass-panel p-6 space-y-4">
          <h3 className="text-base font-bold text-white flex items-center gap-2">
            <BookOpen className="w-4 h-4 text-indigo-400" /> Educational Background
          </h3>

          <div className="grid grid-cols-1 sm:grid-cols-2 gap-4 text-xs">
            <div>
              <label className="block text-slate-400 font-semibold mb-1">Degree</label>
              <input
                type="text"
                value={profile.degree || ''}
                onChange={(e) => setProfile({ ...profile, degree: e.target.value })}
                placeholder="e.g. B.Tech Computer Engineering"
                className="w-full bg-slate-950 text-white p-3 rounded-xl border border-slate-800 focus:outline-none focus:border-blue-500"
              />
            </div>

            <div>
              <label className="block text-slate-400 font-semibold mb-1">Branch / Major</label>
              <input
                type="text"
                value={profile.branch || ''}
                onChange={(e) => setProfile({ ...profile, branch: e.target.value })}
                placeholder="e.g. Computer Science"
                className="w-full bg-slate-950 text-white p-3 rounded-xl border border-slate-800 focus:outline-none focus:border-blue-500"
              />
            </div>

            <div>
              <label className="block text-slate-400 font-semibold mb-1">University</label>
              <input
                type="text"
                value={profile.university || ''}
                onChange={(e) => setProfile({ ...profile, university: e.target.value })}
                placeholder="University Name"
                className="w-full bg-slate-950 text-white p-3 rounded-xl border border-slate-800 focus:outline-none focus:border-blue-500"
              />
            </div>

            <div>
              <label className="block text-slate-400 font-semibold mb-1">Graduation Year</label>
              <input
                type="number"
                value={profile.grad_year || 2025}
                onChange={(e) => setProfile({ ...profile, grad_year: parseInt(e.target.value) })}
                className="w-full bg-slate-950 text-white p-3 rounded-xl border border-slate-800 focus:outline-none focus:border-blue-500"
              />
            </div>
          </div>
        </div>

        {/* Skills Management */}
        <div className="glass-panel p-6 space-y-4">
          <h3 className="text-base font-bold text-white flex items-center gap-2">
            <Sparkles className="w-4 h-4 text-purple-400" /> Technical Skills & Tools
          </h3>

          <div className="flex gap-2">
            <input
              type="text"
              value={newSkill}
              onChange={(e) => setNewSkill(e.target.value)}
              placeholder="Add skill (e.g. Python, SQL, Docker, Machine Learning)..."
              className="flex-1 bg-slate-950 text-xs text-white p-3 rounded-xl border border-slate-800 focus:outline-none focus:border-blue-500"
            />
            <button
              type="button"
              onClick={addSkill}
              className="px-4 py-2 rounded-xl text-xs font-bold bg-blue-600 hover:bg-blue-500 text-white flex items-center gap-1"
            >
              <Plus className="w-4 h-4" /> Add
            </button>
          </div>

          <div className="flex flex-wrap gap-2 pt-2">
            {profile.skills && profile.skills.map((sk, idx) => (
              <span
                key={idx}
                className="px-3 py-1 rounded-xl text-xs font-semibold bg-slate-800 text-slate-200 border border-slate-700 flex items-center gap-1.5"
              >
                <span>{sk}</span>
                <X
                  onClick={() => removeSkill(sk)}
                  className="w-3.5 h-3.5 text-slate-400 hover:text-rose-400 cursor-pointer"
                />
              </span>
            ))}
          </div>
        </div>

        {/* Save Button */}
        <div className="flex justify-end">
          <button
            type="submit"
            disabled={saving}
            className="px-8 py-3 rounded-xl text-sm font-bold bg-gradient-to-r from-blue-600 to-indigo-600 text-white shadow-lg shadow-blue-500/25 flex items-center gap-2"
          >
            <Save className="w-4 h-4" />
            <span>{saving ? 'Saving...' : 'Save Profile Updates'}</span>
          </button>
        </div>

      </form>

      {/* Projects Portfolio Section */}
      <div className="glass-panel p-6 space-y-6">
        <h3 className="text-base font-bold text-white flex items-center gap-2">
          <Code2 className="w-4 h-4 text-emerald-400" /> Portfolio Projects
        </h3>

        {/* Add Project Form */}
        <form onSubmit={handleAddProject} className="p-4 rounded-xl bg-slate-950 border border-slate-800 space-y-3 text-xs">
          <div className="grid grid-cols-1 sm:grid-cols-2 gap-3">
            <input
              type="text"
              placeholder="Project Title (e.g. AI Resume Analyzer)"
              value={newProject.title}
              onChange={(e) => setNewProject({ ...newProject, title: e.target.value })}
              className="bg-slate-900 text-white p-2.5 rounded-lg border border-slate-800 focus:outline-none focus:border-blue-500"
            />
            <input
              type="text"
              placeholder="Technologies Used (e.g. Python, Flask, React, SQL)"
              value={newProject.technologies}
              onChange={(e) => setNewProject({ ...newProject, technologies: e.target.value })}
              className="bg-slate-900 text-white p-2.5 rounded-lg border border-slate-800 focus:outline-none focus:border-blue-500"
            />
          </div>
          <input
            type="text"
            placeholder="Project Description"
            value={newProject.description}
            onChange={(e) => setNewProject({ ...newProject, description: e.target.value })}
            className="w-full bg-slate-900 text-white p-2.5 rounded-lg border border-slate-800 focus:outline-none focus:border-blue-500"
          />
          <button
            type="submit"
            className="px-4 py-2 rounded-lg font-bold bg-emerald-600 hover:bg-emerald-500 text-white text-xs"
          >
            + Add Project to Portfolio
          </button>
        </form>

        {/* Project Cards List */}
        <div className="space-y-3">
          {profile.projects && profile.projects.map(proj => (
            <div key={proj.id} className="p-4 rounded-xl bg-slate-950/60 border border-slate-800 flex items-start justify-between gap-4">
              <div className="space-y-1 text-xs">
                <h4 className="font-bold text-white text-sm">{proj.title}</h4>
                <p className="text-slate-400">{proj.description}</p>
                <div className="text-blue-400 font-semibold pt-1">
                  Tech Stack: {Array.isArray(proj.technologies) ? proj.technologies.join(', ') : proj.technologies}
                </div>
              </div>
              <button
                onClick={() => handleDeleteProject(proj.id)}
                className="p-2 rounded-lg text-slate-500 hover:text-rose-400 hover:bg-slate-900"
              >
                <X className="w-4 h-4" />
              </button>
            </div>
          ))}
        </div>
      </div>

    </div>
  );
};
