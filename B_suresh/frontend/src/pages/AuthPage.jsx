import React, { useState } from 'react';
import { useAuth } from '../context/AuthContext';
import { Cpu, ArrowRight, Sparkles, User, Lock, Mail } from 'lucide-react';

export const AuthPage = ({ initialMode = 'login', onSuccess }) => {
  const [isLogin, setIsLogin] = useState(initialMode === 'login');
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [fullName, setFullName] = useState('');
  const [userType, setUserType] = useState('Fresher');
  const [error, setError] = useState('');
  const [loading, setLoading] = useState(false);

  const { login, register } = useAuth();

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError('');
    setLoading(true);

    try {
      if (isLogin) {
        await login(email, password);
      } else {
        await register(email, password, fullName, userType);
      }
      if (onSuccess) onSuccess();
    } catch (err) {
      setError(err.response?.data?.detail || 'Authentication failed. Please check your credentials.');
    } finally {
      setLoading(false);
    }
  };

  const fillSampleCredentials = (type) => {
    if (type === 'admin') {
      setEmail('admin@aicareerguide.com');
      setPassword('admin123');
    } else {
      setEmail('jaimin@example.com');
      setPassword('user123');
    }
  };

  return (
    <div className="max-w-md mx-auto py-12 px-4">
      <div className="glass-panel p-8 space-y-6">
        
        {/* Brand Header */}
        <div className="text-center space-y-2">
          <div className="w-12 h-12 rounded-2xl bg-gradient-to-tr from-blue-600 via-indigo-600 to-purple-600 flex items-center justify-center mx-auto text-white shadow-xl shadow-blue-500/30">
            <Cpu className="w-6 h-6" />
          </div>
          <h2 className="text-2xl font-black text-white">
            {isLogin ? 'Welcome Back' : 'Create Career Account'}
          </h2>
          <p className="text-xs text-slate-400">
            {isLogin ? 'Sign in to access your personalized recommendations' : 'Get start-to-finish AI career guidance'}
          </p>
        </div>

        {/* Demo Quick Logins */}
        <div className="p-3 rounded-xl bg-slate-950 border border-slate-800 space-y-1.5 text-center">
          <div className="text-[10px] font-bold text-slate-400 uppercase">Quick Demo Login Presets</div>
          <div className="flex justify-center gap-2">
            <button
              type="button"
              onClick={() => fillSampleCredentials('user')}
              className="px-3 py-1 rounded-lg bg-blue-950 text-blue-300 border border-blue-800 text-xs font-semibold"
            >
              Candidate (Jaimin)
            </button>
            <button
              type="button"
              onClick={() => fillSampleCredentials('admin')}
              className="px-3 py-1 rounded-lg bg-rose-950 text-rose-300 border border-rose-800 text-xs font-semibold"
            >
              System Admin
            </button>
          </div>
        </div>

        {error && (
          <div className="p-3 rounded-xl bg-rose-950/80 border border-rose-800 text-rose-200 text-xs font-medium text-center">
            {error}
          </div>
        )}

        {/* Auth Form */}
        <form onSubmit={handleSubmit} className="space-y-4 text-xs">
          
          {!isLogin && (
            <>
              <div>
                <label className="block text-slate-300 font-semibold mb-1">Full Name</label>
                <div className="relative">
                  <User className="w-4 h-4 text-slate-500 absolute left-3.5 top-3" />
                  <input
                    type="text"
                    required
                    value={fullName}
                    onChange={(e) => setFullName(e.target.value)}
                    placeholder="Jaimin Patel"
                    className="w-full bg-slate-950 text-white pl-10 pr-4 py-2.5 rounded-xl border border-slate-800 focus:outline-none focus:border-blue-500"
                  />
                </div>
              </div>

              <div>
                <label className="block text-slate-300 font-semibold mb-1">Candidate Profile Category</label>
                <select
                  value={userType}
                  onChange={(e) => setUserType(e.target.value)}
                  className="w-full bg-slate-950 text-white p-2.5 rounded-xl border border-slate-800 focus:outline-none focus:border-blue-500"
                >
                  <option value="Student">Student (Undergraduate/Postgraduate)</option>
                  <option value="Fresher">Fresher (0-2 years exp)</option>
                  <option value="Experienced">Experienced Job Seeker</option>
                </select>
              </div>
            </>
          )}

          <div>
            <label className="block text-slate-300 font-semibold mb-1">Email Address</label>
            <div className="relative">
              <Mail className="w-4 h-4 text-slate-500 absolute left-3.5 top-3" />
              <input
                type="email"
                required
                value={email}
                onChange={(e) => setEmail(e.target.value)}
                placeholder="candidate@example.com"
                className="w-full bg-slate-950 text-white pl-10 pr-4 py-2.5 rounded-xl border border-slate-800 focus:outline-none focus:border-blue-500"
              />
            </div>
          </div>

          <div>
            <label className="block text-slate-300 font-semibold mb-1">Password</label>
            <div className="relative">
              <Lock className="w-4 h-4 text-slate-500 absolute left-3.5 top-3" />
              <input
                type="password"
                required
                value={password}
                onChange={(e) => setPassword(e.target.value)}
                placeholder="••••••••"
                className="w-full bg-slate-950 text-white pl-10 pr-4 py-2.5 rounded-xl border border-slate-800 focus:outline-none focus:border-blue-500"
              />
            </div>
          </div>

          <button
            type="submit"
            disabled={loading}
            className="w-full py-3 rounded-xl font-bold bg-gradient-to-r from-blue-600 to-indigo-600 hover:from-blue-500 hover:to-indigo-500 text-white shadow-lg shadow-blue-500/25 transition-all text-xs flex items-center justify-center gap-1.5"
          >
            <span>{loading ? 'Processing...' : isLogin ? 'Sign In to Portal' : 'Create Free Profile'}</span>
            <ArrowRight className="w-4 h-4" />
          </button>

        </form>

        {/* Switch Login/Register */}
        <div className="text-center pt-2 border-t border-slate-800">
          <button
            onClick={() => setIsLogin(!isLogin)}
            className="text-xs text-slate-400 hover:text-white transition-colors"
          >
            {isLogin ? "Don't have an account? Sign Up" : "Already have an account? Sign In"}
          </button>
        </div>

      </div>
    </div>
  );
};
