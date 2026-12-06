import React, { useState, useEffect } from 'react';
import { 
  BarChart3, 
  TrendingUp, 
  Layers, 
  Award, 
  Users, 
  FileSpreadsheet, 
  AlertCircle,
  Briefcase,
  CheckCircle2
} from 'lucide-react';
import { apiService } from '../services/api';

export default function StudentAnalytics() {
  const [data, setData] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  const fetchAnalytics = async () => {
    setLoading(true);
    setError(null);
    try {
      const res = await apiService.getAnalytics();
      setData(res);
    } catch (err) {
      setError(err.message || 'Failed to fetch analytics');
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchAnalytics();
  }, []);

  const handleExportCSV = () => {
    if (!data) return;
    let csv = "Department,Total Students,Placed Count,Placement Rate %,Avg CGPA,Avg Tech Score,Avg Aptitude,Avg Comm,Internship Rate %\n";
    data.department_analytics?.forEach(d => {
      csv += `"${d.department}",${d.total_students},${d.placed_count},${d.placement_rate},${d.avg_cgpa},${d.avg_technical},${d.avg_aptitude},${d.avg_communication},${d.internship_rate}\n`;
    });
    
    const blob = new Blob([csv], { type: 'text/csv;charset=utf-8;' });
    const url = URL.createObjectURL(blob);
    const link = document.createElement("a");
    link.setAttribute("href", url);
    link.setAttribute("download", "department_placement_analytics.csv");
    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);
  };

  if (loading) {
    return (
      <div className="p-8 flex flex-col items-center justify-center min-h-[60vh] space-y-4">
        <div className="w-12 h-12 rounded-full border-4 border-indigo-600/30 border-t-indigo-600 animate-spin" />
        <p className="text-sm text-slate-500 font-medium">Computing institutional intelligence & skills gap models...</p>
      </div>
    );
  }

  if (error) {
    return (
      <div className="p-8">
        <div className="p-6 rounded-2xl bg-rose-50 dark:bg-rose-950/40 border border-rose-200 dark:border-rose-900 text-rose-700 dark:text-rose-300">
          <AlertCircle className="w-6 h-6 text-rose-600 mb-2" />
          <h3 className="font-bold">Analytics Loading Error</h3>
          <p className="text-xs mt-1">{error}</p>
          <button
            onClick={fetchAnalytics}
            className="mt-4 px-4 py-2 rounded-xl bg-rose-600 text-white text-xs font-semibold"
          >
            Retry
          </button>
        </div>
      </div>
    );
  }

  return (
    <div className="p-4 lg:p-8 space-y-8 animate-fadeIn max-w-7xl mx-auto">
      {/* Header Banner */}
      <div className="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-4">
        <div>
          <div className="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-indigo-50 dark:bg-indigo-950/60 border border-indigo-200 dark:border-indigo-800 text-indigo-700 dark:text-indigo-300 text-xs font-semibold">
            <BarChart3 className="w-3.5 h-3.5" />
            <span>Institutional Diagnostic Intelligence</span>
          </div>
          <h2 className="text-2xl lg:text-3xl font-extrabold text-slate-900 dark:text-white tracking-tight mt-1">
            Student Performance & Placement Analytics
          </h2>
          <p className="text-xs text-slate-500 dark:text-slate-400">
            Cross-departmental comparisons, skills gap analysis versus corporate benchmarks, and role distribution.
          </p>
        </div>

        <button
          onClick={handleExportCSV}
          className="px-4 py-2.5 rounded-xl border border-slate-200 dark:border-slate-700 bg-white dark:bg-slate-800 hover:bg-slate-50 dark:hover:bg-slate-700 text-slate-700 dark:text-slate-200 text-xs font-semibold flex items-center gap-2 shadow-sm transition-colors"
        >
          <FileSpreadsheet className="w-4 h-4 text-emerald-600" />
          <span>Export Analytics CSV</span>
        </button>
      </div>

      {/* 1. Department-wise Comparative Analytics Grid */}
      <div className="rounded-2xl bg-white dark:bg-slate-900 border border-slate-200/80 dark:border-slate-800 p-6 shadow-sm space-y-4">
        <div className="flex items-center justify-between pb-3 border-b border-slate-100 dark:border-slate-800">
          <div>
            <h3 className="font-bold text-slate-900 dark:text-white text-base">Department Performance & Placement Benchmarks</h3>
            <p className="text-xs text-slate-500 dark:text-slate-400">Comparative metrics for AI & ML, AI & DS, and Cyber Security</p>
          </div>
          <span className="text-xs font-mono text-indigo-600 dark:text-indigo-400">SIET Cohort 2026–2027</span>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
          {data?.department_analytics?.map((dept, idx) => (
            <div key={idx} className="p-5 rounded-2xl bg-slate-50/60 dark:bg-slate-800/40 border border-slate-200/80 dark:border-slate-800 space-y-4">
              <div className="flex items-center justify-between">
                <span className="font-extrabold text-slate-900 dark:text-white text-base">
                  {dept.department}
                </span>
                <span className="px-2.5 py-1 rounded-full text-xs font-extrabold bg-indigo-100 dark:bg-indigo-950 text-indigo-700 dark:text-indigo-300">
                  {dept.placement_rate}% Placed
                </span>
              </div>

              <div className="grid grid-cols-2 gap-3 text-xs">
                <div className="p-2.5 rounded-xl bg-white dark:bg-slate-900 border border-slate-100 dark:border-slate-800">
                  <span className="text-slate-400 block text-[11px]">Total Cohort</span>
                  <span className="font-bold text-slate-900 dark:text-white text-sm">{dept.total_students}</span>
                </div>
                <div className="p-2.5 rounded-xl bg-white dark:bg-slate-900 border border-slate-100 dark:border-slate-800">
                  <span className="text-slate-400 block text-[11px]">Placed Count</span>
                  <span className="font-bold text-emerald-600 text-sm">{dept.placed_count}</span>
                </div>
                <div className="p-2.5 rounded-xl bg-white dark:bg-slate-900 border border-slate-100 dark:border-slate-800">
                  <span className="text-slate-400 block text-[11px]">Average CGPA</span>
                  <span className="font-bold text-indigo-600 text-sm">{dept.avg_cgpa}</span>
                </div>
                <div className="p-2.5 rounded-xl bg-white dark:bg-slate-900 border border-slate-100 dark:border-slate-800">
                  <span className="text-slate-400 block text-[11px]">Avg Technical</span>
                  <span className="font-bold text-cyan-600 text-sm">{dept.avg_technical}/100</span>
                </div>
              </div>

              <div className="space-y-1.5 text-xs text-slate-500">
                <div className="flex justify-between">
                  <span>Internship Rate:</span>
                  <strong className="text-slate-800 dark:text-slate-200">{dept.internship_rate}%</strong>
                </div>
                <div className="flex justify-between">
                  <span>Zero-Backlog Students:</span>
                  <strong className="text-slate-800 dark:text-slate-200">{dept.zero_backlogs_rate}%</strong>
                </div>
                <div className="flex justify-between">
                  <span>Avg Communication:</span>
                  <strong className="text-slate-800 dark:text-slate-200">{dept.avg_communication}/100</strong>
                </div>
              </div>
            </div>
          ))}
        </div>
      </div>

      {/* 2. Skills Gap Analysis Against Corporate Benchmarks */}
      <div className="rounded-2xl bg-white dark:bg-slate-900 border border-slate-200/80 dark:border-slate-800 p-6 shadow-sm space-y-4">
        <div className="flex items-center justify-between pb-3 border-b border-slate-100 dark:border-slate-800">
          <div>
            <h3 className="font-bold text-slate-900 dark:text-white text-base">Skills Gap Analysis</h3>
            <p className="text-xs text-slate-500 dark:text-slate-400">Department average proficiency vs. Industry recruiter baseline thresholds</p>
          </div>
          <div className="flex items-center gap-2 text-xs">
            <span className="px-2 py-0.5 rounded bg-emerald-100 text-emerald-800 font-medium">Surplus (+ve)</span>
            <span className="px-2 py-0.5 rounded bg-rose-100 text-rose-800 font-medium">Deficit (-ve)</span>
          </div>
        </div>

        <div className="overflow-x-auto">
          <table className="w-full text-left text-xs">
            <thead>
              <tr className="border-b border-slate-200 dark:border-slate-800 text-slate-400 font-semibold uppercase tracking-wider">
                <th className="py-3 px-4">Department</th>
                <th className="py-3 px-4">Technical Score vs 72.0 Target</th>
                <th className="py-3 px-4">Aptitude Score vs 70.0 Target</th>
                <th className="py-3 px-4">Communication vs 68.0 Target</th>
                <th className="py-3 px-4">Academic Index vs 72.0 Target</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-slate-100 dark:divide-slate-800/60 font-medium">
              {data?.skills_gap?.map((gap, idx) => (
                <tr key={idx} className="hover:bg-slate-50/80 dark:hover:bg-slate-800/40 transition-colors">
                  <td className="py-3.5 px-4 font-bold text-slate-900 dark:text-white">
                    {gap.department}
                  </td>
                  <td className="py-3.5 px-4">
                    <div className="flex items-center gap-2">
                      <span className="text-slate-700 dark:text-slate-300">{gap.technical_current}</span>
                      <span className={`text-[11px] font-bold px-1.5 py-0.5 rounded ${
                        gap.technical_gap >= 0 ? 'bg-emerald-100 text-emerald-700 dark:bg-emerald-950 dark:text-emerald-300' : 'bg-rose-100 text-rose-700 dark:bg-rose-950 dark:text-rose-300'
                      }`}>
                        {gap.technical_gap >= 0 ? `+${gap.technical_gap}` : gap.technical_gap}
                      </span>
                    </div>
                  </td>
                  <td className="py-3.5 px-4">
                    <div className="flex items-center gap-2">
                      <span className="text-slate-700 dark:text-slate-300">{gap.aptitude_current}</span>
                      <span className={`text-[11px] font-bold px-1.5 py-0.5 rounded ${
                        gap.aptitude_gap >= 0 ? 'bg-emerald-100 text-emerald-700 dark:bg-emerald-950 dark:text-emerald-300' : 'bg-rose-100 text-rose-700 dark:bg-rose-950 dark:text-rose-300'
                      }`}>
                        {gap.aptitude_gap >= 0 ? `+${gap.aptitude_gap}` : gap.aptitude_gap}
                      </span>
                    </div>
                  </td>
                  <td className="py-3.5 px-4">
                    <div className="flex items-center gap-2">
                      <span className="text-slate-700 dark:text-slate-300">{gap.communication_current}</span>
                      <span className={`text-[11px] font-bold px-1.5 py-0.5 rounded ${
                        gap.communication_gap >= 0 ? 'bg-emerald-100 text-emerald-700 dark:bg-emerald-950 dark:text-emerald-300' : 'bg-rose-100 text-rose-700 dark:bg-rose-950 dark:text-rose-300'
                      }`}>
                        {gap.communication_gap >= 0 ? `+${gap.communication_gap}` : gap.communication_gap}
                      </span>
                    </div>
                  </td>
                  <td className="py-3.5 px-4">
                    <div className="flex items-center gap-2">
                      <span className="text-slate-700 dark:text-slate-300">{gap.academic_current}</span>
                      <span className={`text-[11px] font-bold px-1.5 py-0.5 rounded ${
                        gap.academic_gap >= 0 ? 'bg-emerald-100 text-emerald-700 dark:bg-emerald-950 dark:text-emerald-300' : 'bg-rose-100 text-rose-700 dark:bg-rose-950 dark:text-rose-300'
                      }`}>
                        {gap.academic_gap >= 0 ? `+${gap.academic_gap}` : gap.academic_gap}
                      </span>
                    </div>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>

      {/* 3. Preferred Role Distribution & Gender Diversity */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {/* Role Preferences */}
        <div className="rounded-2xl bg-white dark:bg-slate-900 border border-slate-200/80 dark:border-slate-800 p-6 shadow-sm space-y-4">
          <div className="flex items-center justify-between pb-3 border-b border-slate-100 dark:border-slate-800">
            <h4 className="font-bold text-slate-900 dark:text-white text-sm flex items-center gap-2">
              <Briefcase className="w-4 h-4 text-indigo-600" />
              Role Preferences & Placement Conversion
            </h4>
            <span className="text-xs text-slate-400">By Career Track</span>
          </div>

          <div className="space-y-2.5 max-h-72 overflow-y-auto">
            {data?.role_distribution?.map((item, idx) => (
              <div key={idx} className="p-3 rounded-xl bg-slate-50 dark:bg-slate-800/40 border border-slate-100 dark:border-slate-800 flex items-center justify-between text-xs">
                <div>
                  <div className="font-bold text-slate-900 dark:text-white">{item.role}</div>
                  <div className="text-[11px] text-slate-500">{item.count} Candidates Interested</div>
                </div>
                <div className="text-right">
                  <span className="font-extrabold text-indigo-600 dark:text-indigo-400 text-sm">
                    {item.placement_rate}%
                  </span>
                  <div className="text-[10px] text-slate-400">{item.placed} Placed</div>
                </div>
              </div>
            ))}
          </div>
        </div>

        {/* Gender Placement Diversity */}
        <div className="rounded-2xl bg-white dark:bg-slate-900 border border-slate-200/80 dark:border-slate-800 p-6 shadow-sm space-y-4">
          <div className="flex items-center justify-between pb-3 border-b border-slate-100 dark:border-slate-800">
            <h4 className="font-bold text-slate-900 dark:text-white text-sm flex items-center gap-2">
              <Users className="w-4 h-4 text-cyan-600" />
              Gender Demographics & Placement Equity
            </h4>
            <span className="text-xs text-emerald-600 font-semibold">Inclusive Hiring</span>
          </div>

          <div className="space-y-4 pt-2">
            {data?.gender_metrics?.map((gen, idx) => (
              <div key={idx} className="p-4 rounded-xl bg-slate-50/70 dark:bg-slate-800/40 border border-slate-100 dark:border-slate-800 space-y-2">
                <div className="flex justify-between items-center text-xs">
                  <span className="font-bold text-slate-900 dark:text-white">{gen.gender} Candidates ({gen.total})</span>
                  <span className="font-extrabold text-emerald-600 dark:text-emerald-400">{gen.rate}% Placement Rate</span>
                </div>
                <div className="h-2.5 w-full rounded-full bg-slate-200 dark:bg-slate-800 overflow-hidden">
                  <div
                    style={{ width: `${gen.rate}%` }}
                    className="h-full rounded-full bg-gradient-to-r from-emerald-500 to-cyan-500"
                  />
                </div>
                <div className="flex justify-between text-[11px] text-slate-400">
                  <span>Avg CGPA: <strong className="text-slate-700 dark:text-slate-300">{gen.avg_cgpa}</strong></span>
                  <span>Avg Technical: <strong className="text-slate-700 dark:text-slate-300">{gen.avg_tech}/100</strong></span>
                  <span>Placed: <strong className="text-slate-700 dark:text-slate-300">{gen.placed}</strong></span>
                </div>
              </div>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
}
