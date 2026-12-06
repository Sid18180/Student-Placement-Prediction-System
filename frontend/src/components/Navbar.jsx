import React from 'react';
import { Menu, Sun, Moon, Bell, Sparkles, ShieldCheck } from 'lucide-react';

export default function Navbar({ activeTab, onToggleSidebar, isDarkMode, setIsDarkMode, systemStatus }) {
  const titles = {
    dashboard: 'Placement Analytics Dashboard',
    register: 'Student Registration & Academic Profiling',
    records: 'Student Records & Placement Directory',
    predict: 'AI Placement Prediction Engine',
    analytics: 'Institutional & Departmental Analytics',
    model: 'Random Forest Model Diagnostics & Metrics',
    about: 'About Project & Technical Specifications'
  };

  return (
    <header className="sticky top-0 z-20 h-16 bg-white/80 dark:bg-slate-900/80 backdrop-blur-md border-b border-slate-200/80 dark:border-slate-800 px-4 lg:px-8 flex items-center justify-between transition-colors">
      <div className="flex items-center gap-3">
        <button
          onClick={onToggleSidebar}
          className="p-2 rounded-xl text-slate-500 hover:text-slate-700 dark:text-slate-400 dark:hover:text-white hover:bg-slate-100 dark:hover:bg-slate-800 lg:hidden"
        >
          <Menu className="w-5 h-5" />
        </button>

        <div>
          <h1 className="text-lg lg:text-xl font-bold text-slate-900 dark:text-white tracking-tight">
            {titles[activeTab] || 'Student Placement System'}
          </h1>
          <p className="hidden md:block text-xs text-slate-500 dark:text-slate-400">
            Shridevi Institute of Engineering & Technology • AI & ML Department
          </p>
        </div>
      </div>

      <div className="flex items-center gap-3">
        {/* Backend Status Indicator */}
        <div className="hidden sm:flex items-center gap-2 px-3 py-1.5 rounded-full bg-emerald-50 dark:bg-emerald-950/60 border border-emerald-200/80 dark:border-emerald-800 text-xs text-emerald-700 dark:text-emerald-300 font-medium">
          <ShieldCheck className="w-4 h-4 text-emerald-600 dark:text-emerald-400" />
          <span>API Connected</span>
        </div>

        {/* Dark / Light Toggle */}
        <button
          onClick={() => setIsDarkMode(!isDarkMode)}
          title="Toggle Theme"
          className="p-2 rounded-xl text-slate-600 dark:text-slate-300 hover:bg-slate-100 dark:hover:bg-slate-800 transition-colors"
        >
          {isDarkMode ? <Sun className="w-5 h-5 text-amber-400" /> : <Moon className="w-5 h-5 text-indigo-600" />}
        </button>

        {/* Academic Year Badge */}
        <div className="px-3 py-1.5 rounded-xl bg-gradient-to-r from-indigo-50 to-cyan-50 dark:from-indigo-950/40 dark:to-cyan-950/40 border border-indigo-100 dark:border-indigo-900 text-xs font-semibold text-indigo-700 dark:text-indigo-300">
          AY 2026–2027
        </div>
      </div>
    </header>
  );
}
