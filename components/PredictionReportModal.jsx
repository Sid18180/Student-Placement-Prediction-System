import React from 'react';
import { X, Printer, Download, Award, CheckCircle2, AlertTriangle, ShieldCheck } from 'lucide-react';

export default function PredictionReportModal({ result, student, isOpen, onClose }) {
  if (!isOpen || !result) return null;

  const handlePrint = () => {
    window.print();
  };

  const isPlaced = result.prediction === 'Placed';
  const name = student?.student_name || 'Student Candidate';
  const id = student?.student_id || 'SIET-DEMO';
  const dept = student?.department || 'AI & ML';

  return (
    <div className="fixed inset-0 z-50 flex items-center justify-center p-4 bg-slate-950/70 backdrop-blur-sm">
      <div className="bg-white dark:bg-slate-900 rounded-2xl max-w-3xl w-full border border-slate-200 dark:border-slate-800 shadow-2xl overflow-hidden flex flex-col max-h-[92vh]">
        {/* Modal Toolbar */}
        <div className="p-4 border-b border-slate-200 dark:border-slate-800 flex items-center justify-between bg-slate-50 dark:bg-slate-800/60 print:hidden">
          <div className="flex items-center gap-2 text-sm font-semibold text-slate-800 dark:text-slate-200">
            <Award className="w-4 h-4 text-indigo-600" />
            <span>AI Placement Prediction Dossier</span>
          </div>
          <div className="flex items-center gap-2">
            <button
              onClick={handlePrint}
              className="px-3.5 py-1.5 rounded-xl bg-indigo-600 hover:bg-indigo-700 text-white text-xs font-semibold flex items-center gap-1.5 shadow-md shadow-indigo-600/20 transition-all"
            >
              <Printer className="w-3.5 h-3.5" />
              <span>Download / Print PDF</span>
            </button>
            <button
              onClick={onClose}
              className="p-1.5 rounded-lg text-slate-400 hover:text-slate-600 dark:hover:text-white hover:bg-slate-200 dark:hover:bg-slate-700 transition-colors"
            >
              <X className="w-4 h-4" />
            </button>
          </div>
        </div>

        {/* Printable Report Canvas */}
        <div id="printable-report" className="p-8 overflow-y-auto space-y-6 text-slate-800 dark:text-slate-200 bg-white dark:bg-slate-900">
          {/* Institutional Header */}
          <div className="border-b-2 border-indigo-600 pb-5 text-center relative">
            <div className="text-xs uppercase tracking-wider font-bold text-indigo-600 dark:text-indigo-400">
              Shridevi Institute of Engineering and Technology, Tumkur
            </div>
            <h2 className="text-xl font-extrabold text-slate-900 dark:text-white mt-1">
              Department of Artificial Intelligence & Machine Learning
            </h2>
            <p className="text-xs text-slate-500 dark:text-slate-400 mt-1">
              Student Performance & Placement Prediction System • Academic Year 2026–2027
            </p>
            <div className="mt-2 inline-flex items-center gap-1.5 px-2.5 py-0.5 rounded-full bg-slate-100 dark:bg-slate-800 text-[11px] font-mono text-slate-600 dark:text-slate-300">
              <ShieldCheck className="w-3.5 h-3.5 text-emerald-600" />
              Official ML Diagnostic Dossier • Ref: {id}-{new Date().getFullYear()}
            </div>
          </div>

          {/* Student Profile Overview */}
          <div className="grid grid-cols-2 sm:grid-cols-4 gap-3 p-4 rounded-xl bg-slate-50 dark:bg-slate-800/60 border border-slate-200/80 dark:border-slate-800 text-xs">
            <div>
              <span className="text-slate-400 block font-medium">Candidate Name</span>
              <span className="font-bold text-slate-900 dark:text-white text-sm">{name}</span>
            </div>
            <div>
              <span className="text-slate-400 block font-medium">Student ID</span>
              <span className="font-bold font-mono text-slate-900 dark:text-white">{id}</span>
            </div>
            <div>
              <span className="text-slate-400 block font-medium">Department</span>
              <span className="font-bold text-slate-900 dark:text-white">{dept}</span>
            </div>
            <div>
              <span className="text-slate-400 block font-medium">Evaluation Date</span>
              <span className="font-bold text-slate-900 dark:text-white">{new Date().toLocaleDateString()}</span>
            </div>
          </div>

          {/* Primary Prediction Verdict Banner */}
          <div className={`p-5 rounded-2xl border ${
            isPlaced 
              ? 'bg-emerald-50/70 dark:bg-emerald-950/40 border-emerald-200 dark:border-emerald-800 text-emerald-900 dark:text-emerald-100'
              : 'bg-rose-50/70 dark:bg-rose-950/40 border-rose-200 dark:border-rose-800 text-rose-900 dark:text-rose-100'
          }`}>
            <div className="flex items-start gap-4">
              <div className={`w-12 h-12 rounded-xl flex items-center justify-center shrink-0 ${
                isPlaced ? 'bg-emerald-100 text-emerald-600' : 'bg-rose-100 text-rose-600'
              }`}>
                {isPlaced ? <CheckCircle2 className="w-7 h-7" /> : <AlertTriangle className="w-7 h-7" />}
              </div>
              <div className="flex-1">
                <div className="flex items-center justify-between">
                  <span className="text-xs font-bold uppercase tracking-wider opacity-75">
                    Machine Learning Classification
                  </span>
                  <span className={`px-2.5 py-0.5 rounded-full text-xs font-bold ${
                    isPlaced ? 'bg-emerald-600 text-white' : 'bg-rose-600 text-white'
                  }`}>
                    {result.prediction}
                  </span>
                </div>
                <h3 className="text-base font-bold mt-1">
                  {result.verdict_message}
                </h3>
                <p className="text-xs opacity-90 mt-1 leading-relaxed">
                  {result.sub_message}
                </p>
              </div>
            </div>
          </div>

          {/* Key Evaluation Metrics Grid */}
          <div className="grid grid-cols-2 sm:grid-cols-4 gap-3">
            <div className="p-3.5 rounded-xl border border-slate-200 dark:border-slate-800 bg-white dark:bg-slate-900 text-center">
              <span className="text-[11px] text-slate-400 block font-medium">CGPA</span>
              <span className="text-xl font-bold text-slate-900 dark:text-white">
                {result.input_features?.cgpa?.toFixed(2) || '0.00'}
              </span>
              <span className="text-[10px] text-indigo-600 dark:text-indigo-400 font-semibold block mt-0.5">
                {result.assessments?.academic?.level}
              </span>
            </div>
            <div className="p-3.5 rounded-xl border border-slate-200 dark:border-slate-800 bg-white dark:bg-slate-900 text-center">
              <span className="text-[11px] text-slate-400 block font-medium">Technical Score</span>
              <span className="text-xl font-bold text-slate-900 dark:text-white">
                {result.input_features?.technical_skills || 0}/100
              </span>
              <span className="text-[10px] text-indigo-600 dark:text-indigo-400 font-semibold block mt-0.5">
                {result.assessments?.technical?.level}
              </span>
            </div>
            <div className="p-3.5 rounded-xl border border-slate-200 dark:border-slate-800 bg-white dark:bg-slate-900 text-center">
              <span className="text-[11px] text-slate-400 block font-medium">Aptitude Score</span>
              <span className="text-xl font-bold text-slate-900 dark:text-white">
                {result.input_features?.aptitude_score || 0}/100
              </span>
              <span className="text-[10px] text-emerald-600 dark:text-emerald-400 font-semibold block mt-0.5">
                {result.input_features?.aptitude_score >= 65 ? 'Screening Ready' : 'Needs Practice'}
              </span>
            </div>
            <div className="p-3.5 rounded-xl border border-slate-200 dark:border-slate-800 bg-white dark:bg-slate-900 text-center">
              <span className="text-[11px] text-slate-400 block font-medium">Readiness Index</span>
              <span className="text-xl font-bold text-indigo-600 dark:text-indigo-400">
                {result.placement_readiness_score}%
              </span>
              <span className="text-[10px] text-slate-500 font-semibold block mt-0.5">
                Composite Score
              </span>
            </div>
          </div>

          {/* AI-Based Personalized Recommendations */}
          <div>
            <h4 className="text-xs font-bold uppercase tracking-wider text-slate-400 mb-3">
              Targeted AI Improvement Recommendations
            </h4>
            <div className="space-y-2.5">
              {result.recommendations && result.recommendations.map((rec, idx) => (
                <div key={idx} className="p-3 rounded-xl bg-slate-50 dark:bg-slate-800/60 border border-slate-200/80 dark:border-slate-800 text-xs">
                  <div className="flex items-center justify-between mb-1">
                    <span className="font-bold text-slate-900 dark:text-white flex items-center gap-1.5">
                      <span className="w-1.5 h-1.5 rounded-full bg-indigo-500"></span>
                      {rec.title}
                    </span>
                    <span className={`text-[10px] font-semibold px-2 py-0.5 rounded-full ${
                      rec.priority === 'High' ? 'bg-rose-100 text-rose-700 dark:bg-rose-950 dark:text-rose-300' :
                      rec.priority === 'Critical' ? 'bg-red-100 text-red-700' :
                      'bg-indigo-100 text-indigo-700 dark:bg-indigo-950 dark:text-indigo-300'
                    }`}>
                      {rec.category} • {rec.priority} Priority
                    </span>
                  </div>
                  <p className="text-slate-600 dark:text-slate-400 leading-relaxed text-[11px]">
                    {rec.description}
                  </p>
                </div>
              ))}
            </div>
          </div>

          {/* Official Disclaimer */}
          <div className="p-3 rounded-xl bg-slate-100 dark:bg-slate-800/50 border border-slate-200 dark:border-slate-700/60 text-[10px] text-slate-500 dark:text-slate-400 leading-relaxed">
            <strong>Model Disclaimer:</strong> {result.disclaimer}
          </div>

          {/* Footer Signature Block */}
          <div className="pt-6 border-t border-slate-200 dark:border-slate-800 flex justify-between items-end text-xs text-slate-400">
            <div>
              <p className="font-semibold text-slate-700 dark:text-slate-300">Training & Placement Cell</p>
              <p>Shridevi Institute of Engg & Tech</p>
            </div>
            <div className="text-right">
              <p className="font-semibold text-slate-700 dark:text-slate-300">Dept. Coordinator (AI & ML)</p>
              <p>Academic Year 2026–2027</p>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
