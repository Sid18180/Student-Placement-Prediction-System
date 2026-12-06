import React, { useState, useEffect } from 'react';
import { 
  Users, 
  UserCheck, 
  TrendingUp, 
  GraduationCap, 
  CalendarCheck, 
  AlertCircle, 
  Sparkles,
  ArrowRight,
  Download,
  RefreshCw,
  Award,
  ChevronRight
} from 'lucide-react';
import StatCard from '../components/StatCard';
import { apiService } from '../services/api';

export default function Dashboard({ setActiveTab }) {
  const [data, setData] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  const fetchDashboard = async () => {
    setLoading(true);
    setError(null);
    try {
      const res = await apiService.getDashboard();
      setData(res);
    } catch (err) {
      setError(err.message || 'Failed to load dashboard data');
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchDashboard();
  }, []);

  if (loading) {
    return (
      <div className="p-8 flex flex-col items-center justify-center min-h-[60vh] space-y-4">
        <div className="w-12 h-12 rounded-full border-4 border-indigo-600/30 border-t-indigo-600 animate-spin" />
        <p className="text-sm text-slate-500 font-medium">Aggregating institutional placement metrics...</p>
      </div>
    );
  }

  if (error) {
    return (
      <div className="p-8">
        <div className="p-6 rounded-2xl bg-rose-50 dark:bg-rose-950/40 border border-rose-200 dark:border-rose-900 text-rose-700 dark:text-rose-300">
          <div className="flex items-center gap-3">
            <AlertCircle className="w-6 h-6 text-rose-600" />
            <div>
              <h3 className="font-bold">Failed to load dashboard</h3>
              <p className="text-xs mt-1">{error}</p>
            </div>
          </div>
          <button
            onClick={fetchDashboard}
            className="mt-4 px-4 py-2 rounded-xl bg-rose-600 hover:bg-rose-700 text-white text-xs font-semibold"
          >
            Retry Loading
          </button>
        </div>
      </div>
    );
  }

  return (
    <div className="p-4 lg:p-8 space-y-8 animate-fadeIn">
      {/* Top Banner / Welcome */}
      <div className="relative overflow-hidden rounded-3xl bg-gradient-to-r from-slate-900 via-indigo-950 to-slate-900 text-white p-6 lg:p-8 shadow-xl border border-slate-800">
        <div className="absolute top-0 right-0 w-96 h-96 bg-gradient-to-br from-indigo-500/20 via-cyan-500/10 to-transparent rounded-full blur-3xl pointer-events-none" />

        <div className="relative z-10 flex flex-col md:flex-row items-start md:items-center justify-between gap-6">
          <div className="space-y-2 max-w-2xl">
            <div className="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-indigo-500/20 border border-indigo-400/30 text-indigo-300 text-xs font-semibold">
              <Sparkles className="w-3.5 h-3.5" />
              <span>AI Placement Intelligence Engine</span>
            </div>
            <h2 className="text-2xl lg:text-3xl font-extrabold tracking-tight">
              Student Performance & Placement Prediction
            </h2>
            <p className="text-sm text-slate-300 leading-relaxed">
              Real-time predictive forecasting powered by Random Forest Machine Learning. Calibrated for 
              academic benchmarks, skill assessments, and campus placement eligibility.
            </p>
          </div>

          <div className="flex flex-wrap items-center gap-3">
            <button
              onClick={() => setActiveTab('predict')}
              className="px-5 py-2.5 rounded-xl bg-gradient-to-r from-indigo-500 to-cyan-500 hover:from-indigo-600 hover:to-cyan-600 text-white font-semibold text-xs flex items-center gap-2 shadow-lg shadow-indigo-500/25 transition-all"
            >
              <span>Predict Placement</span>
              <ArrowRight className="w-4 h-4" />
            </button>
            <button
              onClick={() => setActiveTab('register')}
              className="px-4 py-2.5 rounded-xl bg-white/10 hover:bg-white/20 text-white border border-white/20 font-semibold text-xs transition-colors"
            >
              Register Student
            </button>
            <button
              onClick={fetchDashboard}
              title="Refresh Analytics"
              className="p-2.5 rounded-xl bg-white/10 hover:bg-white/20 text-white border border-white/20 transition-colors"
            >
              <RefreshCw className="w-4 h-4" />
            </button>
          </div>
        </div>

        {/* Demo Data Notice */}
        <div className="mt-6 pt-4 border-t border-white/10 flex items-center justify-between text-xs text-slate-400">
          <div className="flex items-center gap-2">
            <span className="w-2 h-2 rounded-full bg-cyan-400"></span>
            <span>Dataset: Shridevi Institute of Engineering & Technology (AIML, AIDS, Cyber Security)</span>
          </div>
          <span className="px-2 py-0.5 rounded bg-cyan-500/20 border border-cyan-400/30 text-cyan-300 font-mono text-[10px]">
            Demo Sample Data
          </span>
        </div>
      </div>

      {/* 6 Core Stat Cards */}
      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-6 gap-4">
        <StatCard
          title="Total Students"
          value={data?.total_students || 0}
          icon={Users}
          color="indigo"
          badge="Active"
          subtext="Enrolled batch candidates"
        />
        <StatCard
          title="Placement Eligible"
          value={data?.eligible_students || 0}
          icon={UserCheck}
          color="emerald"
          badge={`${Math.round(((data?.eligible_students || 0)/(data?.total_students || 1))*100)}%`}
          badgeColor="emerald"
          subtext="CGPA ≥ 6.5 & 0 Backlogs"
        />
        <StatCard
          title="Placement Rate"
          value={`${data?.placement_rate || 0}%`}
          icon={TrendingUp}
          color="cyan"
          badge="ML Forecast"
          subtext="Random Forest prediction"
        />
        <StatCard
          title="Average CGPA"
          value={data?.average_cgpa || '0.00'}
          icon={GraduationCap}
          color="purple"
          badge="/ 10.0"
          subtext="Institutional cumulative"
        />
        <StatCard
          title="Avg Attendance"
          value={`${data?.average_attendance || 0}%`}
          icon={CalendarCheck}
          color="amber"
          badge="Good"
          subtext="Academic session tracking"
        />
        <StatCard
          title="Needs Support"
          value={data?.requiring_improvement || 0}
          icon={AlertCircle}
          color="rose"
          badge="Intervene"
          badgeColor="rose"
          subtext="Low CGPA, Backlogs or Skills"
        />
      </div>

      {/* Primary Visualizations Grid */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        {/* 1. Placement vs Non-Placement Pie / Radial Breakdown */}
        <div className="rounded-2xl bg-white dark:bg-slate-900 border border-slate-200/80 dark:border-slate-800 p-6 shadow-sm">
          <div className="flex items-center justify-between mb-4">
            <div>
              <h3 className="font-bold text-slate-900 dark:text-white text-base">Placement Distribution</h3>
              <p className="text-xs text-slate-500 dark:text-slate-400">Placed vs. In-Progress Candidates</p>
            </div>
            <span className="text-[10px] font-mono px-2 py-0.5 rounded bg-slate-100 dark:bg-slate-800 text-slate-500">
              Binary ML Target
            </span>
          </div>

          <div className="space-y-4 pt-2">
            {/* Visual Bar Indicator */}
            <div className="h-4 w-full rounded-full bg-slate-100 dark:bg-slate-800 overflow-hidden flex">
              <div 
                style={{ width: `${data?.placement_rate || 0}%` }}
                className="bg-gradient-to-r from-emerald-500 to-teal-400 h-full rounded-l-full transition-all duration-500"
              />
              <div 
                style={{ width: `${100 - (data?.placement_rate || 0)}%` }}
                className="bg-gradient-to-r from-rose-500 to-pink-500 h-full rounded-r-full transition-all duration-500"
              />
            </div>

            <div className="grid grid-cols-2 gap-3 pt-2">
              <div className="p-3.5 rounded-xl bg-emerald-50/60 dark:bg-emerald-950/30 border border-emerald-100 dark:border-emerald-900/40">
                <div className="flex items-center gap-2 mb-1">
                  <span className="w-2.5 h-2.5 rounded-full bg-emerald-500"></span>
                  <span className="text-xs font-semibold text-emerald-800 dark:text-emerald-300">Predicted Placed</span>
                </div>
                <div className="text-2xl font-extrabold text-emerald-600 dark:text-emerald-400">
                  {data?.placement_pie?.[0]?.value || 0}
                </div>
                <div className="text-[11px] text-emerald-700/80 dark:text-emerald-400/80 font-medium">
                  {data?.placement_pie?.[0]?.percentage || 0}% of cohort
                </div>
              </div>

              <div className="p-3.5 rounded-xl bg-rose-50/60 dark:bg-rose-950/30 border border-rose-100 dark:border-rose-900/40">
                <div className="flex items-center gap-2 mb-1">
                  <span className="w-2.5 h-2.5 rounded-full bg-rose-500"></span>
                  <span className="text-xs font-semibold text-rose-800 dark:text-rose-300">In Progress / Unplaced</span>
                </div>
                <div className="text-2xl font-extrabold text-rose-600 dark:text-rose-400">
                  {data?.placement_pie?.[1]?.value || 0}
                </div>
                <div className="text-[11px] text-rose-700/80 dark:text-rose-400/80 font-medium">
                  {data?.placement_pie?.[1]?.percentage || 0}% of cohort
                </div>
              </div>
            </div>

            <div className="p-3 rounded-xl bg-slate-50 dark:bg-slate-800/50 border border-slate-100 dark:border-slate-800 text-xs text-slate-500 dark:text-slate-400 flex items-center justify-between">
              <span>Model Classification Threshold:</span>
              <span className="font-semibold text-slate-800 dark:text-slate-200">0.50 (Calibrated)</span>
            </div>
          </div>
        </div>

        {/* 2. Department-wise Placement Bar Chart */}
        <div className="rounded-2xl bg-white dark:bg-slate-900 border border-slate-200/80 dark:border-slate-800 p-6 shadow-sm lg:col-span-2">
          <div className="flex items-center justify-between mb-4">
            <div>
              <h3 className="font-bold text-slate-900 dark:text-white text-base">Department-wise Placement Performance</h3>
              <p className="text-xs text-slate-500 dark:text-slate-400">AI & ML, AI & DS, and Cyber Security</p>
            </div>
            <span className="text-xs font-semibold text-indigo-600 dark:text-indigo-400">Placement %</span>
          </div>

          <div className="space-y-4 pt-2">
            {data?.department_placements?.map((dept, idx) => (
              <div key={idx} className="space-y-1.5">
                <div className="flex items-center justify-between text-xs">
                  <span className="font-bold text-slate-800 dark:text-slate-200">{dept.department}</span>
                  <div className="flex items-center gap-3">
                    <span className="text-slate-500 dark:text-slate-400">Avg CGPA: <strong className="text-slate-700 dark:text-slate-300">{dept.avg_cgpa}</strong></span>
                    <span className="font-bold text-indigo-600 dark:text-indigo-400">{dept.placed}/{dept.total} ({dept.placement_rate}%)</span>
                  </div>
                </div>
                <div className="h-3 w-full rounded-full bg-slate-100 dark:bg-slate-800 overflow-hidden flex">
                  <div 
                    style={{ width: `${dept.placement_rate}%` }}
                    className={`h-full rounded-full transition-all duration-500 ${
                      idx === 0 ? 'bg-gradient-to-r from-indigo-500 to-indigo-600' :
                      idx === 1 ? 'bg-gradient-to-r from-cyan-500 to-blue-600' :
                      'bg-gradient-to-r from-purple-500 to-indigo-500'
                    }`}
                  />
                </div>
              </div>
            ))}
          </div>

          <div className="mt-6 pt-4 border-t border-slate-100 dark:border-slate-800 grid grid-cols-3 gap-2 text-center text-xs">
            <div className="p-2 rounded-xl bg-slate-50 dark:bg-slate-800/50">
              <span className="text-slate-400 block text-[11px]">AI & ML Lead</span>
              <span className="font-bold text-slate-800 dark:text-slate-200">Highest Tech Score</span>
            </div>
            <div className="p-2 rounded-xl bg-slate-50 dark:bg-slate-800/50">
              <span className="text-slate-400 block text-[11px]">AI & DS Lead</span>
              <span className="font-bold text-slate-800 dark:text-slate-200">High Aptitude Avg</span>
            </div>
            <div className="p-2 rounded-xl bg-slate-50 dark:bg-slate-800/50">
              <span className="text-slate-400 block text-[11px]">Cyber Security</span>
              <span className="font-bold text-slate-800 dark:text-slate-200">Zero-Backlog Ratio</span>
            </div>
          </div>
        </div>
      </div>

      {/* Secondary Visualizations Grid */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        {/* 3. CGPA Distribution Chart */}
        <div className="rounded-2xl bg-white dark:bg-slate-900 border border-slate-200/80 dark:border-slate-800 p-6 shadow-sm">
          <div className="flex items-center justify-between mb-4">
            <div>
              <h3 className="font-bold text-slate-900 dark:text-white text-base">CGPA Distribution</h3>
              <p className="text-xs text-slate-500 dark:text-slate-400">Cohort academic grading tiers</p>
            </div>
            <GraduationCap className="w-5 h-5 text-indigo-500" />
          </div>

          <div className="space-y-3 pt-2">
            {data?.cgpa_distribution?.map((item, idx) => (
              <div key={idx} className="space-y-1">
                <div className="flex justify-between text-xs">
                  <span className="font-semibold text-slate-700 dark:text-slate-300">{item.range}</span>
                  <span className="text-slate-500 dark:text-slate-400">{item.count} students ({item.percentage}%)</span>
                </div>
                <div className="h-2 w-full rounded-full bg-slate-100 dark:bg-slate-800 overflow-hidden">
                  <div
                    style={{ width: `${item.percentage}%`, backgroundColor: item.color }}
                    className="h-full rounded-full transition-all duration-500"
                  />
                </div>
              </div>
            ))}
          </div>
        </div>

        {/* 4. Skills Performance Chart */}
        <div className="rounded-2xl bg-white dark:bg-slate-900 border border-slate-200/80 dark:border-slate-800 p-6 shadow-sm">
          <div className="flex items-center justify-between mb-4">
            <div>
              <h3 className="font-bold text-slate-900 dark:text-white text-base">Skills Performance Benchmarks</h3>
              <p className="text-xs text-slate-500 dark:text-slate-400">Placed vs. Unplaced skill comparisons</p>
            </div>
            <Award className="w-5 h-5 text-cyan-500" />
          </div>

          <div className="space-y-4 pt-2">
            {data?.skills_performance?.map((skill, idx) => (
              <div key={idx} className="space-y-1.5 p-3 rounded-xl bg-slate-50 dark:bg-slate-800/40 border border-slate-100 dark:border-slate-800">
                <div className="flex justify-between text-xs">
                  <span className="font-bold text-slate-800 dark:text-slate-200">{skill.skill}</span>
                  <span className="text-indigo-600 dark:text-indigo-400 font-bold">{skill.overall}/100</span>
                </div>
                <div className="flex items-center gap-2 text-[11px] text-slate-500">
                  <span className="text-emerald-600 dark:text-emerald-400 font-semibold">Placed: {skill.placed}</span>
                  <span>•</span>
                  <span className="text-rose-500 dark:text-rose-400 font-semibold">Unplaced: {skill.not_placed}</span>
                  <span>•</span>
                  <span className="text-slate-400">Target: {skill.benchmark}</span>
                </div>
              </div>
            ))}
          </div>
        </div>

        {/* 6. Placement Readiness Overview */}
        <div className="rounded-2xl bg-white dark:bg-slate-900 border border-slate-200/80 dark:border-slate-800 p-6 shadow-sm">
          <div className="flex items-center justify-between mb-4">
            <div>
              <h3 className="font-bold text-slate-900 dark:text-white text-base">Placement Readiness Overview</h3>
              <p className="text-xs text-slate-500 dark:text-slate-400">Holistic readiness index categorization</p>
            </div>
            <TrendingUp className="w-5 h-5 text-emerald-500" />
          </div>

          <div className="space-y-3 pt-2">
            {data?.readiness_overview?.map((tier, idx) => (
              <div key={idx} className="p-3 rounded-xl border border-slate-100 dark:border-slate-800/80 bg-white dark:bg-slate-900">
                <div className="flex items-center justify-between text-xs mb-1">
                  <span className="font-bold text-slate-800 dark:text-slate-200">{tier.category}</span>
                  <span className={`px-2 py-0.5 rounded text-[10px] font-bold ${
                    tier.status === 'Ready' ? 'bg-emerald-100 dark:bg-emerald-950 text-emerald-700 dark:text-emerald-300' :
                    tier.status === 'Progressing' ? 'bg-blue-100 dark:bg-blue-950 text-blue-700 dark:text-blue-300' :
                    tier.status === 'Developing' ? 'bg-amber-100 dark:bg-amber-950 text-amber-700 dark:text-amber-300' :
                    'bg-rose-100 dark:bg-rose-950 text-rose-700 dark:text-rose-300'
                  }`}>
                    {tier.status}
                  </span>
                </div>
                <div className="flex justify-between items-center text-[11px] text-slate-500">
                  <span>{tier.count} Candidates</span>
                  <span className="font-semibold text-slate-700 dark:text-slate-300">{tier.percentage}%</span>
                </div>
              </div>
            ))}
          </div>
        </div>
      </div>

      {/* 5. Student Performance Trends Section */}
      <div className="rounded-2xl bg-white dark:bg-slate-900 border border-slate-200/80 dark:border-slate-800 p-6 shadow-sm">
        <div className="flex items-center justify-between mb-4">
          <div>
            <h3 className="font-bold text-slate-900 dark:text-white text-base">Student Performance Trends Across CGPA Bands</h3>
            <p className="text-xs text-slate-500 dark:text-slate-400">Correlation between academic standing, technical competence, and placement outcomes</p>
          </div>
        </div>

        <div className="overflow-x-auto">
          <table className="w-full text-left text-xs">
            <thead>
              <tr className="border-b border-slate-200 dark:border-slate-800 text-slate-400 font-semibold uppercase tracking-wider">
                <th className="py-3 px-4">Academic Band</th>
                <th className="py-3 px-4">Avg Technical Score</th>
                <th className="py-3 px-4">Avg Aptitude Score</th>
                <th className="py-3 px-4">Avg Communication</th>
                <th className="py-3 px-4">Placement Conversion</th>
                <th className="py-3 px-4 text-right">Cohort Size</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-slate-100 dark:divide-slate-800/60 font-medium">
              {data?.trends?.map((tr, idx) => (
                <tr key={idx} className="hover:bg-slate-50/80 dark:hover:bg-slate-800/40 transition-colors">
                  <td className="py-3 px-4 font-bold text-slate-800 dark:text-slate-200">{tr.band}</td>
                  <td className="py-3 px-4 text-indigo-600 dark:text-indigo-400">{tr.avg_technical}/100</td>
                  <td className="py-3 px-4 text-slate-600 dark:text-slate-300">{tr.avg_aptitude}/100</td>
                  <td className="py-3 px-4 text-slate-600 dark:text-slate-300">{tr.avg_communication}/100</td>
                  <td className="py-3 px-4">
                    <span className={`px-2.5 py-0.5 rounded-full text-[11px] font-bold ${
                      tr.placement_rate >= 75 ? 'bg-emerald-100 dark:bg-emerald-950 text-emerald-700 dark:text-emerald-300' :
                      tr.placement_rate >= 50 ? 'bg-blue-100 dark:bg-blue-950 text-blue-700 dark:text-blue-300' :
                      'bg-rose-100 dark:bg-rose-950 text-rose-700 dark:text-rose-300'
                    }`}>
                      {tr.placement_rate}%
                    </span>
                  </td>
                  <td className="py-3 px-4 text-right text-slate-500">{tr.count}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );
}
