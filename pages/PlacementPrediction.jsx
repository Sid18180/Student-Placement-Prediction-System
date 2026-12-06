import React, { useState, useEffect } from 'react';
import { 
  BrainCircuit, 
  Sparkles, 
  CheckCircle2, 
  AlertTriangle, 
  TrendingUp, 
  Award, 
  BookOpen, 
  Briefcase, 
  Printer, 
  History, 
  RotateCcw,
  ShieldAlert,
  ArrowRight
} from 'lucide-react';
import { apiService } from '../services/api';
import PredictionReportModal from '../components/PredictionReportModal';

export default function PlacementPrediction() {
  // Input features in EXACT order as explicitly requested:
  // 1. CGPA
  // 2. Aptitude Score
  // 3. Technical Skills
  // 4. Communication Skills
  const [formData, setFormData] = useState({
    cgpa: 7.8,
    aptitude_score: 72.0,
    technical_skills: 80.0,
    communication_skills: 75.0,
    // Contextual information
    student_name: 'Aditi Rao',
    student_id: 'SIET-2026-AIML-0142',
    department: 'AI & ML',
    backlogs: 0,
    internship_completed: 'Yes',
    preferred_job_role: 'Machine Learning Engineer'
  });

  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState(null);
  const [error, setError] = useState(null);
  const [history, setHistory] = useState([]);
  const [historyLoading, setHistoryLoading] = useState(false);
  const [showDossier, setShowDossier] = useState(false);

  const fetchHistory = async () => {
    setHistoryLoading(true);
    try {
      const res = await apiService.getPredictionHistory();
      setHistory(res.history || []);
    } catch (err) {
      console.error(err);
    } finally {
      setHistoryLoading(false);
    }
  };

  useEffect(() => {
    fetchHistory();
  }, []);

  const handleSliderChange = (name, val) => {
    setFormData(prev => ({ ...prev, [name]: parseFloat(val) }));
  };

  const handleChange = (e) => {
    const { name, value } = e.target;
    setFormData(prev => ({ ...prev, [name]: value }));
  };

  const handlePredict = async (e) => {
    e.preventDefault();
    setLoading(true);
    setError(null);
    try {
      // Validate bounds
      if (formData.cgpa < 0 || formData.cgpa > 10) {
        throw new Error('CGPA must be between 0.0 and 10.0');
      }
      if (formData.aptitude_score < 0 || formData.aptitude_score > 100) {
        throw new Error('Aptitude score must be between 0 and 100');
      }
      if (formData.technical_skills < 0 || formData.technical_skills > 100) {
        throw new Error('Technical skills must be between 0 and 100');
      }
      if (formData.communication_skills < 0 || formData.communication_skills > 100) {
        throw new Error('Communication skills must be between 0 and 100');
      }

      const res = await apiService.predictPlacement({
        cgpa: parseFloat(formData.cgpa),
        aptitude_score: parseFloat(formData.aptitude_score),
        technical_skills: parseFloat(formData.technical_skills),
        communication_skills: parseFloat(formData.communication_skills),
        backlogs: parseInt(formData.backlogs || 0),
        internship_completed: formData.internship_completed,
        preferred_job_role: formData.preferred_job_role,
        student_name: formData.student_name,
        student_id: formData.student_id,
        department: formData.department
      });

      setResult(res);
      fetchHistory();
    } catch (err) {
      setError(err.message || 'Prediction calculation failed');
    } finally {
      setLoading(false);
    }
  };

  const loadPreset = (type) => {
    if (type === 'exact_cutoff') {
      setFormData({
        cgpa: 7.50,
        aptitude_score: 75.0,
        technical_skills: 75.0,
        communication_skills: 75.0,
        student_name: 'Aditi Rao',
        student_id: 'SIET-2026-AIML-0142',
        department: 'AI & ML',
        backlogs: 0,
        internship_completed: 'No',
        preferred_job_role: 'Machine Learning Engineer'
      });
    } else if (type === 'high') {
      setFormData({
        cgpa: 8.85,
        aptitude_score: 88.0,
        technical_skills: 92.0,
        communication_skills: 85.0,
        student_name: 'Aarav Sharma',
        student_id: 'SIET-2026-AIML-0088',
        department: 'AI & ML',
        backlogs: 0,
        internship_completed: 'Yes',
        preferred_job_role: 'Machine Learning Engineer'
      });
    } else if (type === 'moderate') {
      setFormData({
        cgpa: 7.20,
        aptitude_score: 65.0,
        technical_skills: 68.0,
        communication_skills: 64.0,
        student_name: 'Pooja Hegde',
        student_id: 'SIET-2026-AIDS-0125',
        department: 'AI & DS',
        backlogs: 0,
        internship_completed: 'No',
        preferred_job_role: 'Data Scientist'
      });
    } else {
      setFormData({
        cgpa: 5.90,
        aptitude_score: 45.0,
        technical_skills: 48.0,
        communication_skills: 52.0,
        student_name: 'Nikhil Patil',
        student_id: 'SIET-2026-CYS-0204',
        department: 'Cyber Security',
        backlogs: 1,
        internship_completed: 'No',
        preferred_job_role: 'Cybersecurity Analyst'
      });
    }
  };

  const isPlaced = result?.prediction === 'Placed';

  return (
    <div className="p-4 lg:p-8 space-y-8 animate-fadeIn max-w-7xl mx-auto">
      {/* Top Banner */}
      <div className="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-4">
        <div>
          <div className="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-indigo-50 dark:bg-indigo-950/60 border border-indigo-200 dark:border-indigo-800 text-indigo-700 dark:text-indigo-300 text-xs font-semibold">
            <BrainCircuit className="w-3.5 h-3.5" />
            <span>Random Forest Predictive Engine</span>
          </div>
          <h2 className="text-2xl lg:text-3xl font-extrabold text-slate-900 dark:text-white tracking-tight mt-1">
            Student Placement Prediction Module
          </h2>
          <p className="text-xs text-slate-500 dark:text-slate-400">
            Calibrated multi-variable classification evaluating candidates on 4 core academic & skill parameters.
          </p>
        </div>

        {/* Quick Demo Presets */}
        <div className="flex flex-wrap items-center gap-2">
          <span className="text-xs font-semibold text-slate-400">Presets:</span>
          <button
            type="button"
            onClick={() => loadPreset('exact_cutoff')}
            className="px-2.5 py-1 rounded-lg bg-indigo-100 dark:bg-indigo-950 text-indigo-700 dark:text-indigo-300 border border-indigo-300 dark:border-indigo-700 text-xs font-bold hover:bg-indigo-200"
          >
            Exact Cutoff (7.5 & 75s)
          </button>
          <button
            type="button"
            onClick={() => loadPreset('high')}
            className="px-2.5 py-1 rounded-lg bg-emerald-50 dark:bg-emerald-950 text-emerald-700 dark:text-emerald-300 border border-emerald-200 dark:border-emerald-800 text-xs font-semibold hover:bg-emerald-100"
          >
            High Scorer
          </button>
          <button
            type="button"
            onClick={() => loadPreset('moderate')}
            className="px-2.5 py-1 rounded-lg bg-blue-50 dark:bg-blue-950 text-blue-700 dark:text-blue-300 border border-blue-200 dark:border-blue-800 text-xs font-semibold hover:bg-blue-100"
          >
            Below Cutoff
          </button>
          <button
            type="button"
            onClick={() => loadPreset('at_risk')}
            className="px-2.5 py-1 rounded-lg bg-rose-50 dark:bg-rose-950 text-rose-700 dark:text-rose-300 border border-rose-200 dark:border-rose-800 text-xs font-semibold hover:bg-rose-100"
          >
            At-Risk
          </button>
        </div>
      </div>

      {/* Constant Numbers Institutional Policy Notice */}
      <div className="p-4 rounded-2xl bg-indigo-50/80 dark:bg-indigo-950/40 border border-indigo-200 dark:border-indigo-800 flex items-start gap-3.5 text-xs shadow-sm">
        <Sparkles className="w-5 h-5 text-indigo-600 shrink-0 mt-0.5" />
        <div className="space-y-1">
          <div className="font-bold text-indigo-950 dark:text-indigo-200 text-sm">
            Institutional Placement Policy — Mandatory Constant Score Thresholds
          </div>
          <p className="text-indigo-900/90 dark:text-indigo-300 leading-relaxed text-[11px]">
            A candidate qualifies for <strong>Placed</strong> status <em>strictly if and only if</em> all constant criteria are achieved:
            <strong> CGPA ≥ 7.50 / 10</strong>, <strong>Aptitude Score ≥ 75.0 / 100</strong>, <strong>Technical Skills ≥ 75.0 / 100</strong>, and <strong>Communication Skills ≥ 75.0 / 100</strong> (with 0 active backlogs). Meeting these exact scores yields a Placement Readiness Score of <strong>75.0%</strong>. If any metric is below these thresholds, the outcome is <strong>Not Placed</strong>.
          </p>
        </div>
      </div>

      {error && (
        <div className="p-4 rounded-xl bg-rose-50 dark:bg-rose-950/40 border border-rose-200 dark:border-rose-800 text-rose-800 dark:text-rose-200 text-xs flex items-center gap-2">
          <ShieldAlert className="w-4 h-4 shrink-0" />
          <span>{error}</span>
        </div>
      )}

      {/* Main Grid: Input Form & Results */}
      <div className="grid grid-cols-1 lg:grid-cols-12 gap-8 items-start">
        {/* Left Column: Input Form (5 cols) */}
        <div className="lg:col-span-5 space-y-6">
          <form onSubmit={handlePredict} className="rounded-2xl bg-white dark:bg-slate-900 border border-slate-200/80 dark:border-slate-800 p-6 shadow-sm space-y-5">
            <div className="flex items-center justify-between pb-3 border-b border-slate-100 dark:border-slate-800">
              <span className="font-bold text-slate-900 dark:text-white text-sm flex items-center gap-2">
                <Sparkles className="w-4 h-4 text-indigo-600" />
                Input Diagnostic Features
              </span>
              <span className="text-[11px] text-slate-400 font-mono">Order 1 → 4</span>
            </div>

            {/* Feature 1: CGPA */}
            <div className="space-y-1.5 p-3 rounded-xl bg-indigo-50/40 dark:bg-slate-800/40 border border-indigo-100/60 dark:border-slate-700">
              <div className="flex items-center justify-between text-xs font-semibold">
                <label className="text-slate-800 dark:text-slate-200 flex items-center gap-1.5">
                  <span className="w-5 h-5 rounded-md bg-indigo-600 text-white flex items-center justify-center text-[10px] font-bold">1</span>
                  <span>CGPA (0 - 10.0)</span>
                </label>
                <span className="text-base font-extrabold text-indigo-600 dark:text-indigo-400 font-mono">
                  {Number(formData.cgpa).toFixed(2)}
                </span>
              </div>
              <input
                type="range"
                min="4.0"
                max="10.0"
                step="0.05"
                value={formData.cgpa}
                onChange={(e) => handleSliderChange('cgpa', e.target.value)}
                className="w-full h-2 bg-slate-200 dark:bg-slate-700 rounded-lg appearance-none cursor-pointer accent-indigo-600"
              />
              <div className="flex justify-between text-[10px] text-slate-400">
                <span>Min: 4.0</span>
                <span>Cutoff: 6.5</span>
                <span>Max: 10.0</span>
              </div>
            </div>

            {/* Feature 2: Aptitude Score */}
            <div className="space-y-1.5 p-3 rounded-xl bg-cyan-50/40 dark:bg-slate-800/40 border border-cyan-100/60 dark:border-slate-700">
              <div className="flex items-center justify-between text-xs font-semibold">
                <label className="text-slate-800 dark:text-slate-200 flex items-center gap-1.5">
                  <span className="w-5 h-5 rounded-md bg-cyan-600 text-white flex items-center justify-center text-[10px] font-bold">2</span>
                  <span>Aptitude Score (0 - 100)</span>
                </label>
                <span className="text-base font-extrabold text-cyan-600 dark:text-cyan-400 font-mono">
                  {formData.aptitude_score}/100
                </span>
              </div>
              <input
                type="range"
                min="20"
                max="100"
                step="1"
                value={formData.aptitude_score}
                onChange={(e) => handleSliderChange('aptitude_score', e.target.value)}
                className="w-full h-2 bg-slate-200 dark:bg-slate-700 rounded-lg appearance-none cursor-pointer accent-cyan-600"
              />
              <div className="flex justify-between text-[10px] text-slate-400">
                <span>Min: 20</span>
                <span>Cutoff: 60</span>
                <span>Max: 100</span>
              </div>
            </div>

            {/* Feature 3: Technical Skills */}
            <div className="space-y-1.5 p-3 rounded-xl bg-violet-50/40 dark:bg-slate-800/40 border border-violet-100/60 dark:border-slate-700">
              <div className="flex items-center justify-between text-xs font-semibold">
                <label className="text-slate-800 dark:text-slate-200 flex items-center gap-1.5">
                  <span className="w-5 h-5 rounded-md bg-violet-600 text-white flex items-center justify-center text-[10px] font-bold">3</span>
                  <span>Technical Skills (0 - 100)</span>
                </label>
                <span className="text-base font-extrabold text-violet-600 dark:text-violet-400 font-mono">
                  {formData.technical_skills}/100
                </span>
              </div>
              <input
                type="range"
                min="20"
                max="100"
                step="1"
                value={formData.technical_skills}
                onChange={(e) => handleSliderChange('technical_skills', e.target.value)}
                className="w-full h-2 bg-slate-200 dark:bg-slate-700 rounded-lg appearance-none cursor-pointer accent-violet-600"
              />
              <div className="flex justify-between text-[10px] text-slate-400">
                <span>Min: 20</span>
                <span>Cutoff: 65</span>
                <span>Max: 100</span>
              </div>
            </div>

            {/* Feature 4: Communication Skills */}
            <div className="space-y-1.5 p-3 rounded-xl bg-purple-50/40 dark:bg-slate-800/40 border border-purple-100/60 dark:border-slate-700">
              <div className="flex items-center justify-between text-xs font-semibold">
                <label className="text-slate-800 dark:text-slate-200 flex items-center gap-1.5">
                  <span className="w-5 h-5 rounded-md bg-purple-600 text-white flex items-center justify-center text-[10px] font-bold">4</span>
                  <span>Communication Skills (0 - 100)</span>
                </label>
                <span className="text-base font-extrabold text-purple-600 dark:text-purple-400 font-mono">
                  {formData.communication_skills}/100
                </span>
              </div>
              <input
                type="range"
                min="20"
                max="100"
                step="1"
                value={formData.communication_skills}
                onChange={(e) => handleSliderChange('communication_skills', e.target.value)}
                className="w-full h-2 bg-slate-200 dark:bg-slate-700 rounded-lg appearance-none cursor-pointer accent-purple-600"
              />
              <div className="flex justify-between text-[10px] text-slate-400">
                <span>Min: 20</span>
                <span>Cutoff: 60</span>
                <span>Max: 100</span>
              </div>
            </div>

            {/* Candidate Metadata Accordion */}
            <div className="pt-2 border-t border-slate-100 dark:border-slate-800 space-y-3">
              <div className="grid grid-cols-2 gap-3 text-xs">
                <div>
                  <label className="text-slate-500 block mb-1">Student Name</label>
                  <input
                    type="text"
                    name="student_name"
                    value={formData.student_name}
                    onChange={handleChange}
                    className="w-full px-2.5 py-1.5 rounded-lg bg-slate-50 dark:bg-slate-800 border border-slate-200 dark:border-slate-700 text-slate-900 dark:text-white"
                  />
                </div>
                <div>
                  <label className="text-slate-500 block mb-1">Department</label>
                  <select
                    name="department"
                    value={formData.department}
                    onChange={handleChange}
                    className="w-full px-2.5 py-1.5 rounded-lg bg-slate-50 dark:bg-slate-800 border border-slate-200 dark:border-slate-700 text-slate-900 dark:text-white font-medium"
                  >
                    <option value="AI & ML">AI & ML</option>
                    <option value="AI & DS">AI & DS</option>
                    <option value="Cyber Security">Cyber Security</option>
                  </select>
                </div>
                <div>
                  <label className="text-slate-500 block mb-1">Active Backlogs</label>
                  <input
                    type="number"
                    min="0"
                    name="backlogs"
                    value={formData.backlogs}
                    onChange={handleChange}
                    className="w-full px-2.5 py-1.5 rounded-lg bg-slate-50 dark:bg-slate-800 border border-slate-200 dark:border-slate-700 text-slate-900 dark:text-white"
                  />
                </div>
                <div>
                  <label className="text-slate-500 block mb-1">Internship</label>
                  <select
                    name="internship_completed"
                    value={formData.internship_completed}
                    onChange={handleChange}
                    className="w-full px-2.5 py-1.5 rounded-lg bg-slate-50 dark:bg-slate-800 border border-slate-200 dark:border-slate-700 text-slate-900 dark:text-white"
                  >
                    <option value="Yes">Yes</option>
                    <option value="No">No</option>
                  </select>
                </div>
              </div>
            </div>

            <button
              type="submit"
              disabled={loading}
              className="w-full py-3 rounded-xl bg-gradient-to-r from-indigo-600 to-cyan-600 hover:from-indigo-700 hover:to-cyan-700 text-white font-bold text-xs uppercase tracking-wider shadow-lg shadow-indigo-600/25 flex items-center justify-center gap-2 transition-all"
            >
              {loading ? (
                <>
                  <span className="w-4 h-4 border-2 border-white/30 border-t-white rounded-full animate-spin" />
                  <span>Computing Inference...</span>
                </>
              ) : (
                <>
                  <BrainCircuit className="w-4 h-4" />
                  <span>Execute ML Placement Prediction</span>
                </>
              )}
            </button>
          </form>
        </div>

        {/* Right Column: Prediction Results & Assessments (7 cols) */}
        <div className="lg:col-span-7 space-y-6">
          {!result ? (
            <div className="rounded-2xl border-2 border-dashed border-slate-200 dark:border-slate-800 p-12 text-center space-y-4">
              <div className="w-16 h-16 rounded-2xl bg-indigo-50 dark:bg-indigo-950/60 text-indigo-600 flex items-center justify-center mx-auto">
                <BrainCircuit className="w-8 h-8" />
              </div>
              <h3 className="font-bold text-slate-800 dark:text-slate-200 text-base">
                Awaiting Feature Input
              </h3>
              <p className="text-xs text-slate-500 max-w-md mx-auto leading-relaxed">
                Adjust the 4 core inputs (CGPA, Aptitude, Technical Skills, Communication Skills) on the left 
                and click <strong>Execute ML Placement Prediction</strong> to generate real-time AI classification and personalized recommendations.
              </p>
            </div>
          ) : (
            <div className="space-y-6 animate-fadeIn">
              {/* Primary Verdict Card */}
              <div className={`p-6 rounded-2xl border shadow-md ${
                isPlaced 
                  ? 'bg-gradient-to-br from-emerald-50 via-teal-50/50 to-white dark:from-emerald-950/40 dark:to-slate-900 border-emerald-200 dark:border-emerald-800'
                  : 'bg-gradient-to-br from-rose-50 via-pink-50/50 to-white dark:from-rose-950/40 dark:to-slate-900 border-rose-200 dark:border-rose-800'
              }`}>
                <div className="flex items-start justify-between gap-4">
                  <div className="flex items-start gap-4">
                    <div className={`w-14 h-14 rounded-2xl flex items-center justify-center shrink-0 shadow-md ${
                      isPlaced ? 'bg-emerald-500 text-white' : 'bg-rose-500 text-white'
                    }`}>
                      {isPlaced ? <CheckCircle2 className="w-8 h-8" /> : <AlertTriangle className="w-8 h-8" />}
                    </div>
                    <div>
                      <div className="flex items-center gap-2">
                        <span className={`px-2.5 py-0.5 rounded-full text-xs font-extrabold uppercase tracking-wider ${
                          isPlaced ? 'bg-emerald-100 text-emerald-800 dark:bg-emerald-900 dark:text-emerald-200' : 'bg-rose-100 text-rose-800 dark:bg-rose-900 dark:text-rose-200'
                        }`}>
                          Prediction: {result.prediction}
                        </span>
                        <span className="text-xs text-slate-400 font-mono">
                          Confidence: {result.model_probability?.confidence}%
                        </span>
                      </div>
                      <h3 className={`text-xl font-extrabold mt-2 ${
                        isPlaced ? 'text-emerald-950 dark:text-emerald-100' : 'text-rose-950 dark:text-rose-100'
                      }`}>
                        {result.verdict_message}
                      </h3>
                      <p className={`text-xs mt-1 leading-relaxed ${
                        isPlaced ? 'text-emerald-800/80 dark:text-emerald-200/80' : 'text-rose-800/80 dark:text-rose-200/80'
                      }`}>
                        {result.sub_message}
                      </p>
                    </div>
                  </div>

                  <button
                    onClick={() => setShowDossier(true)}
                    className="px-3.5 py-2 rounded-xl bg-white dark:bg-slate-800 border border-slate-200 dark:border-slate-700 hover:bg-slate-50 text-slate-800 dark:text-slate-200 text-xs font-semibold flex items-center gap-1.5 shadow-sm transition-all shrink-0"
                  >
                    <Printer className="w-4 h-4 text-indigo-600" />
                    <span>Dossier PDF</span>
                  </button>
                </div>

                {/* Readiness Score Progress Bar */}
                <div className="mt-6 pt-5 border-t border-slate-200/60 dark:border-slate-800/60">
                  <div className="flex justify-between items-center text-xs mb-2">
                    <span className="font-bold text-slate-700 dark:text-slate-300">
                      Placement Readiness Score
                    </span>
                    <span className="font-extrabold text-indigo-600 dark:text-indigo-400 text-sm">
                      {result.placement_readiness_score}%
                    </span>
                  </div>
                  <div className="h-3 w-full rounded-full bg-slate-200 dark:bg-slate-800 overflow-hidden">
                    <div
                      style={{ width: `${result.placement_readiness_score}%` }}
                      className={`h-full rounded-full transition-all duration-700 ${
                        result.placement_readiness_score >= 70 ? 'bg-gradient-to-r from-emerald-500 to-teal-400' :
                        result.placement_readiness_score >= 50 ? 'bg-gradient-to-r from-blue-500 to-indigo-500' :
                        'bg-gradient-to-r from-amber-500 to-rose-500'
                      }`}
                    />
                  </div>
                </div>
              </div>

              {/* 3 Core Assessments Cards */}
              <div className="grid grid-cols-1 sm:grid-cols-3 gap-4">
                {/* Academic Assessment */}
                <div className="p-4 rounded-xl bg-white dark:bg-slate-900 border border-slate-200/80 dark:border-slate-800 space-y-1">
                  <span className="text-[10px] font-bold uppercase tracking-wider text-slate-400">Academic Standing</span>
                  <div className="text-base font-bold text-slate-900 dark:text-white">
                    {result.assessments?.academic?.level}
                  </div>
                  <p className="text-[11px] text-slate-500 leading-snug">
                    {result.assessments?.academic?.summary}
                  </p>
                </div>

                {/* Technical Skills Assessment */}
                <div className="p-4 rounded-xl bg-white dark:bg-slate-900 border border-slate-200/80 dark:border-slate-800 space-y-1">
                  <span className="text-[10px] font-bold uppercase tracking-wider text-slate-400">Technical Skills</span>
                  <div className="text-base font-bold text-cyan-600 dark:text-cyan-400">
                    {result.assessments?.technical?.level}
                  </div>
                  <p className="text-[11px] text-slate-500 leading-snug">
                    {result.assessments?.technical?.summary}
                  </p>
                </div>

                {/* Communication Skills Assessment */}
                <div className="p-4 rounded-xl bg-white dark:bg-slate-900 border border-slate-200/80 dark:border-slate-800 space-y-1">
                  <span className="text-[10px] font-bold uppercase tracking-wider text-slate-400">Communication Skills</span>
                  <div className="text-base font-bold text-purple-600 dark:text-purple-400">
                    {result.assessments?.communication?.level}
                  </div>
                  <p className="text-[11px] text-slate-500 leading-snug">
                    {result.assessments?.communication?.summary}
                  </p>
                </div>
              </div>

              {/* Personalized AI Improvement Suggestions */}
              <div className="rounded-2xl bg-white dark:bg-slate-900 border border-slate-200/80 dark:border-slate-800 p-6 shadow-sm space-y-4">
                <div className="flex items-center justify-between pb-3 border-b border-slate-100 dark:border-slate-800">
                  <h4 className="font-bold text-slate-900 dark:text-white text-sm flex items-center gap-2">
                    <TrendingUp className="w-4 h-4 text-indigo-600" />
                    Personalized AI Improvement Recommendations
                  </h4>
                  <span className="text-xs text-indigo-600 dark:text-indigo-400 font-semibold">
                    {result.recommendations?.length || 0} Action Items
                  </span>
                </div>

                <div className="space-y-3">
                  {result.recommendations?.map((rec, idx) => (
                    <div key={idx} className="p-3.5 rounded-xl bg-slate-50 dark:bg-slate-800/50 border border-slate-100 dark:border-slate-800 space-y-1 text-xs">
                      <div className="flex items-center justify-between">
                        <span className="font-bold text-slate-900 dark:text-white flex items-center gap-2">
                          <span className="w-1.5 h-1.5 rounded-full bg-indigo-500"></span>
                          {rec.title}
                        </span>
                        <span className={`text-[10px] font-bold px-2 py-0.5 rounded-full ${
                          rec.priority === 'High' ? 'bg-rose-100 dark:bg-rose-950 text-rose-700 dark:text-rose-300' :
                          rec.priority === 'Critical' ? 'bg-red-100 dark:bg-red-950 text-red-700 dark:text-red-300' :
                          'bg-indigo-100 dark:bg-indigo-950 text-indigo-700 dark:text-indigo-300'
                        }`}>
                          {rec.category} • {rec.priority}
                        </span>
                      </div>
                      <p className="text-slate-600 dark:text-slate-400 text-[11px] leading-relaxed">
                        {rec.description}
                      </p>
                    </div>
                  ))}
                </div>
              </div>

              {/* Mandatory Scientific Disclaimer */}
              <div className="p-4 rounded-xl bg-slate-100 dark:bg-slate-800/40 border border-slate-200 dark:border-slate-800 text-[11px] text-slate-500 dark:text-slate-400 leading-relaxed">
                <strong>Model Disclaimer:</strong> {result.disclaimer}
              </div>
            </div>
          )}

          {/* Prediction History Log */}
          <div className="rounded-2xl bg-white dark:bg-slate-900 border border-slate-200/80 dark:border-slate-800 p-6 shadow-sm space-y-4">
            <div className="flex items-center justify-between pb-3 border-b border-slate-100 dark:border-slate-800">
              <span className="font-bold text-slate-900 dark:text-white text-sm flex items-center gap-2">
                <History className="w-4 h-4 text-indigo-600" />
                Recent Diagnostic History
              </span>
              <button
                onClick={fetchHistory}
                className="text-xs text-indigo-600 dark:text-indigo-400 hover:underline flex items-center gap-1 font-semibold"
              >
                <RotateCcw className="w-3 h-3" />
                Refresh
              </button>
            </div>

            {historyLoading ? (
              <div className="text-center py-6 text-xs text-slate-400">Loading history...</div>
            ) : history.length === 0 ? (
              <div className="text-center py-6 text-xs text-slate-400">No predictions recorded yet.</div>
            ) : (
              <div className="divide-y divide-slate-100 dark:divide-slate-800/60 max-h-64 overflow-y-auto text-xs">
                {history.slice(0, 6).map((h) => (
                  <div key={h.id} className="py-2.5 flex items-center justify-between">
                    <div>
                      <div className="font-semibold text-slate-900 dark:text-white">{h.student_name} ({h.department})</div>
                      <div className="text-[11px] text-slate-400">
                        CGPA: {h.cgpa.toFixed(2)} • Tech: {h.technical_skills} • Apt: {h.aptitude_score}
                      </div>
                    </div>
                    <div className="text-right">
                      <span className={`px-2 py-0.5 rounded text-[10px] font-bold ${
                        h.prediction === 'Placed' 
                          ? 'bg-emerald-100 text-emerald-700 dark:bg-emerald-950 dark:text-emerald-300' 
                          : 'bg-rose-100 text-rose-700 dark:bg-rose-950 dark:text-rose-300'
                      }`}>
                        {h.prediction}
                      </span>
                      <div className="text-[10px] text-indigo-600 font-semibold mt-0.5">
                        {h.readiness_score}% Readiness
                      </div>
                    </div>
                  </div>
                ))}
              </div>
            )}
          </div>
        </div>
      </div>

      {/* PDF Report Modal */}
      {showDossier && result && (
        <PredictionReportModal
          result={result}
          student={formData}
          isOpen={showDossier}
          onClose={() => setShowDossier(false)}
        />
      )}
    </div>
  );
}
