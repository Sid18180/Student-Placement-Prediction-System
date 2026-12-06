import React from 'react';

export default function StatCard({ title, value, icon: Icon, subtext, badge, badgeColor = 'emerald', color = 'indigo' }) {
  const colorMaps = {
    indigo: {
      iconBg: 'bg-indigo-50 dark:bg-indigo-950/60 text-indigo-600 dark:text-indigo-400',
      border: 'border-indigo-100 dark:border-indigo-900/40',
      highlight: 'from-indigo-500/10 to-transparent'
    },
    emerald: {
      iconBg: 'bg-emerald-50 dark:bg-emerald-950/60 text-emerald-600 dark:text-emerald-400',
      border: 'border-emerald-100 dark:border-emerald-900/40',
      highlight: 'from-emerald-500/10 to-transparent'
    },
    cyan: {
      iconBg: 'bg-cyan-50 dark:bg-cyan-950/60 text-cyan-600 dark:text-cyan-400',
      border: 'border-cyan-100 dark:border-cyan-900/40',
      highlight: 'from-cyan-500/10 to-transparent'
    },
    amber: {
      iconBg: 'bg-amber-50 dark:bg-amber-950/60 text-amber-600 dark:text-amber-400',
      border: 'border-amber-100 dark:border-amber-900/40',
      highlight: 'from-amber-500/10 to-transparent'
    },
    rose: {
      iconBg: 'bg-rose-50 dark:bg-rose-950/60 text-rose-600 dark:text-rose-400',
      border: 'border-rose-100 dark:border-rose-900/40',
      highlight: 'from-rose-500/10 to-transparent'
    },
    purple: {
      iconBg: 'bg-purple-50 dark:bg-purple-950/60 text-purple-600 dark:text-purple-400',
      border: 'border-purple-100 dark:border-purple-900/40',
      highlight: 'from-purple-500/10 to-transparent'
    }
  };

  const scheme = colorMaps[color] || colorMaps.indigo;

  return (
    <div className="relative overflow-hidden rounded-2xl bg-white dark:bg-slate-900 border border-slate-200/80 dark:border-slate-800 p-5 shadow-sm hover:shadow-md transition-all duration-300">
      <div className={`absolute top-0 right-0 w-32 h-32 bg-gradient-to-bl ${scheme.highlight} rounded-bl-full pointer-events-none`} />

      <div className="flex items-center justify-between mb-3">
        <span className="text-xs font-semibold uppercase tracking-wider text-slate-500 dark:text-slate-400">
          {title}
        </span>
        {Icon && (
          <div className={`w-10 h-10 rounded-xl flex items-center justify-center ${scheme.iconBg}`}>
            <Icon className="w-5 h-5" />
          </div>
        )}
      </div>

      <div className="flex items-baseline gap-2">
        <span className="text-2xl lg:text-3xl font-extrabold text-slate-900 dark:text-white tracking-tight">
          {value}
        </span>
        {badge && (
          <span className={`text-[11px] font-semibold px-2 py-0.5 rounded-full ${
            badgeColor === 'emerald' ? 'bg-emerald-100 dark:bg-emerald-950 text-emerald-700 dark:text-emerald-300' :
            badgeColor === 'rose' ? 'bg-rose-100 dark:bg-rose-950 text-rose-700 dark:text-rose-300' :
            'bg-slate-100 dark:bg-slate-800 text-slate-600 dark:text-slate-300'
          }`}>
            {badge}
          </span>
        )}
      </div>

      {subtext && (
        <p className="mt-2 text-xs text-slate-500 dark:text-slate-400 leading-normal">
          {subtext}
        </p>
      )}
    </div>
  );
}
