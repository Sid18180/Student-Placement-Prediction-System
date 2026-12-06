import React, { useState, useEffect } from 'react';
import Sidebar from './components/Sidebar';
import Navbar from './components/Navbar';
import Dashboard from './pages/Dashboard';
import RegisterStudent from './pages/RegisterStudent';
import StudentRecords from './pages/StudentRecords';
import PlacementPrediction from './pages/PlacementPrediction';
import StudentAnalytics from './pages/StudentAnalytics';
import ModelPerformance from './pages/ModelPerformance';
import AboutProject from './pages/AboutProject';

export default function App() {
  const [activeTab, setActiveTab] = useState('dashboard');
  const [sidebarOpen, setSidebarOpen] = useState(false);
  const [isDarkMode, setIsDarkMode] = useState(() => {
    return localStorage.getItem('siet_theme') === 'dark' || 
      (!localStorage.getItem('siet_theme') && window.matchMedia('(prefers-color-scheme: dark)').matches);
  });

  useEffect(() => {
    if (isDarkMode) {
      document.documentElement.classList.add('dark');
      localStorage.setItem('siet_theme', 'dark');
    } else {
      document.documentElement.classList.remove('dark');
      localStorage.setItem('siet_theme', 'light');
    }
  }, [isDarkMode]);

  const renderContent = () => {
    switch (activeTab) {
      case 'dashboard':
        return <Dashboard setActiveTab={setActiveTab} />;
      case 'register':
        return <RegisterStudent setActiveTab={setActiveTab} />;
      case 'records':
        return <StudentRecords setActiveTab={setActiveTab} />;
      case 'predict':
        return <PlacementPrediction />;
      case 'analytics':
        return <StudentAnalytics />;
      case 'model':
        return <ModelPerformance />;
      case 'about':
        return <AboutProject />;
      default:
        return <Dashboard setActiveTab={setActiveTab} />;
    }
  };

  return (
    <div className="min-h-screen bg-slate-50 dark:bg-slate-950 text-slate-900 dark:text-slate-100 flex transition-colors duration-200">
      {/* Sidebar Navigation */}
      <Sidebar
        activeTab={activeTab}
        setActiveTab={setActiveTab}
        isOpen={sidebarOpen}
        setIsOpen={setSidebarOpen}
      />

      {/* Main Content Area */}
      <div className="flex-1 flex flex-col min-w-0 lg:pl-72">
        <Navbar
          activeTab={activeTab}
          onToggleSidebar={() => setSidebarOpen(!sidebarOpen)}
          isDarkMode={isDarkMode}
          setIsDarkMode={setIsDarkMode}
        />

        <main className="flex-1 pb-16">
          {renderContent()}
        </main>
      </div>
    </div>
  );
}
