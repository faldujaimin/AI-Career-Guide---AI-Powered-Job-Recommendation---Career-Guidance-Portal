import React, { useState } from 'react';
import { AuthProvider, useAuth } from './context/AuthContext';
import { Navbar } from './components/Navbar';
import { Footer } from './components/Footer';
import { ChatWidget } from './components/ChatWidget';

import { LandingPage } from './pages/LandingPage';
import { Dashboard } from './pages/Dashboard';
import { JobsPage } from './pages/JobsPage';
import { ProfilePage } from './pages/ProfilePage';
import { SkillMapPage } from './pages/SkillMapPage';
import { RoadmapPage } from './pages/RoadmapPage';
import { ResumeAnalyzerPage } from './pages/ResumeAnalyzerPage';
import { CareerComparePage } from './pages/CareerComparePage';
import { ProjectsPage } from './pages/ProjectsPage';
import { InterviewPage } from './pages/InterviewPage';
import { AdminPage } from './pages/AdminPage';
import { AuthPage } from './pages/AuthPage';

const MainContent = () => {
  const { user, loading } = useAuth();
  const [activeTab, setActiveTab] = useState('landing');
  const [chatOpen, setChatOpen] = useState(false);

  if (loading) {
    return (
      <div className="min-h-screen bg-slate-950 text-white flex flex-col items-center justify-center space-y-4">
        <div className="w-12 h-12 border-4 border-blue-500 border-t-transparent rounded-full animate-spin"></div>
        <p className="text-sm font-semibold text-slate-400">Loading AI CareerGuide Operating System...</p>
      </div>
    );
  }

  const currentTab = user && (activeTab === 'landing' || activeTab === 'login' || activeTab === 'register') 
    ? 'dashboard' 
    : activeTab;

  return (
    <div className="min-h-screen flex flex-col bg-slate-950 text-slate-100">
      
      {/* Top Navbar */}
      <Navbar activeTab={currentTab} setActiveTab={setActiveTab} />

      {/* Main Page Body */}
      <main className="flex-1 max-w-7xl w-full mx-auto px-4 sm:px-6 py-6">
        {currentTab === 'landing' && (
          <LandingPage
            onGetStarted={() => setActiveTab(user ? 'dashboard' : 'register')}
            onLogin={() => setActiveTab(user ? 'jobs' : 'login')}
          />
        )}
        {currentTab === 'dashboard' && <Dashboard setActiveTab={setActiveTab} />}
        {currentTab === 'jobs' && <JobsPage setActiveTab={setActiveTab} initialSubTab="recommended" />}
        {currentTab === 'tracker' && <JobsPage setActiveTab={setActiveTab} initialSubTab="tracker" />}
        {currentTab === 'skillmap' && <SkillMapPage setActiveTab={setActiveTab} />}
        {currentTab === 'roadmap' && <RoadmapPage setActiveTab={setActiveTab} />}
        {currentTab === 'resume' && <ResumeAnalyzerPage setActiveTab={setActiveTab} />}
        {currentTab === 'compare' && <CareerComparePage setActiveTab={setActiveTab} />}
        {currentTab === 'projects' && <ProjectsPage setActiveTab={setActiveTab} />}
        {currentTab === 'interview' && <InterviewPage setActiveTab={setActiveTab} />}
        {currentTab === 'profile' && <ProfilePage setActiveTab={setActiveTab} />}
        {currentTab === 'admin' && <AdminPage setActiveTab={setActiveTab} />}

        {currentTab === 'login' && (
          <AuthPage initialMode="login" onSuccess={() => setActiveTab('dashboard')} />
        )}
        {currentTab === 'register' && (
          <AuthPage initialMode="register" onSuccess={() => setActiveTab('dashboard')} />
        )}
      </main>

      {/* Interactive AI Career Assistant Floating Widget */}
      {user && <ChatWidget isOpen={chatOpen} setIsOpen={setChatOpen} />}

      {/* Footer */}
      <Footer />

    </div>
  );
};

export function App() {
  return (
    <AuthProvider>
      <MainContent />
    </AuthProvider>
  );
}

export default App;
