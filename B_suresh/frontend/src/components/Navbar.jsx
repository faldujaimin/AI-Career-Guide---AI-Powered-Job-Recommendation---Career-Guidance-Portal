import React from 'react';
import { useAuth } from '../context/AuthContext';
import { 
  Briefcase, Compass, FileText, Cpu, Code2, 
  User, LogOut, Shield, Map, Layers, CheckSquare, Network, Kanban
} from 'lucide-react';

export const Navbar = ({ activeTab, setActiveTab }) => {
  const { user, logout } = useAuth();

  const navItems = [
    { id: 'dashboard', label: 'Dashboard', icon: Compass },
    { id: 'jobs', label: 'Jobs', icon: Briefcase },
    { id: 'tracker', label: 'Tracker', icon: Kanban },
    { id: 'skillmap', label: 'AI Skill Map', icon: Network },
    { id: 'resume', label: 'Resume ATS', icon: FileText },
    { id: 'compare', label: 'Career Compare', icon: Layers },
    { id: 'projects', label: 'Projects', icon: Code2 },
    { id: 'interview', label: 'Interview Prep', icon: CheckSquare },
    { id: 'profile', label: 'Profile', icon: User },
  ];

  if (user?.role === 'admin') {
    navItems.push({ id: 'admin', label: 'Admin Panel', icon: Shield });
  }

  return (
    <header className="sticky top-0 z-40 bg-slate-950/80 backdrop-blur-xl border-b border-slate-800/80 px-4 lg:px-8 py-3.5 transition-all">
      <div className="max-w-7xl mx-auto flex items-center justify-between">
        
        {/* Brand Logo */}
        <div 
          onClick={() => setActiveTab(user ? 'dashboard' : 'landing')} 
          className="flex items-center gap-3 cursor-pointer group"
        >
          <div className="w-10 h-10 rounded-xl bg-gradient-to-tr from-blue-600 via-indigo-500 to-purple-600 flex items-center justify-center shadow-lg shadow-blue-500/25 group-hover:scale-105 transition-all">
            <Cpu className="w-5 h-5 text-white" />
          </div>
          <div>
            <div className="font-extrabold text-xl tracking-tight text-white flex items-center gap-1.5">
              AI Career<span className="gradient-text">Guide</span>
            </div>
            <div className="text-[10px] font-medium text-slate-400 uppercase tracking-widest">Career Intelligence</div>
          </div>
        </div>

        {/* Navigation Tabs */}
        {user ? (
          <nav className="hidden lg:flex items-center gap-1 bg-slate-900/60 p-1.5 rounded-xl border border-slate-800">
            {navItems.map((item) => {
              const Icon = item.icon;
              const isActive = activeTab === item.id;
              return (
                <button
                  key={item.id}
                  onClick={() => setActiveTab(item.id)}
                  className={`flex items-center gap-2 px-3 py-1.5 rounded-lg font-medium text-xs transition-all ${
                    isActive 
                      ? 'bg-blue-600 text-white shadow-md shadow-blue-600/30' 
                      : 'text-slate-400 hover:text-slate-200 hover:bg-slate-800/60'
                  }`}
                >
                  <Icon className="w-3.5 h-3.5" />
                  <span>{item.label}</span>
                </button>
              );
            })}
          </nav>
        ) : null}

        {/* User Auth Info & Actions */}
        <div className="flex items-center gap-3">
          {user ? (
            <div className="flex items-center gap-3">
              <div 
                onClick={() => setActiveTab('profile')} 
                className="hidden sm:flex flex-col text-right cursor-pointer hover:opacity-80 transition-opacity"
              >
                <span className="text-xs font-semibold text-white">{user.full_name}</span>
                <span className="text-[10px] text-blue-400 font-medium capitalize">{user.user_type}</span>
              </div>
              <button
                onClick={logout}
                title="Log out"
                className="p-2 rounded-xl bg-slate-900 hover:bg-rose-950/60 text-slate-400 hover:text-rose-400 border border-slate-800 hover:border-rose-900/50 transition-all"
              >
                <LogOut className="w-4 h-4" />
              </button>
            </div>
          ) : (
            <div className="flex items-center gap-3">
              <button
                onClick={() => setActiveTab('login')}
                className="px-4 py-2 rounded-xl text-xs font-semibold text-slate-300 hover:text-white hover:bg-slate-800 transition-all"
              >
                Sign In
              </button>
              <button
                onClick={() => setActiveTab('register')}
                className="px-4 py-2 rounded-xl text-xs font-semibold bg-gradient-to-r from-blue-600 to-indigo-600 hover:from-blue-500 hover:to-indigo-500 text-white shadow-lg shadow-blue-500/25 transition-all"
              >
                Get Started
              </button>
            </div>
          )}
        </div>
      </div>

      {/* Mobile Nav Menu */}
      {user ? (
        <div className="lg:hidden flex items-center justify-between overflow-x-auto gap-1 pt-3 pb-1 border-t border-slate-900 mt-2">
          {navItems.map((item) => {
            const Icon = item.icon;
            const isActive = activeTab === item.id;
            return (
              <button
                key={item.id}
                onClick={() => setActiveTab(item.id)}
                className={`flex flex-col items-center gap-1 px-2.5 py-1 rounded-lg text-[10px] font-medium shrink-0 transition-all ${
                  isActive ? 'bg-blue-600 text-white' : 'text-slate-400 hover:bg-slate-900'
                }`}
              >
                <Icon className="w-3.5 h-3.5" />
                <span>{item.label}</span>
              </button>
            );
          })}
        </div>
      ) : null}
    </header>
  );
};
