import React, { useState } from 'react';
import { 
  UserPlus, 
  CheckCircle2, 
  AlertCircle, 
  Sparkles, 
  GraduationCap, 
  BookOpen, 
  Brain, 
  Briefcase,
  ArrowRight
} from 'lucide-react';
import { apiService } from '../services/api';
import PredictionReportModal from '../components/PredictionReportModal';

export default function RegisterStudent({ setActiveTab }) {
  const [formData, setFormData] = useState({
    student_id: `SIET-2026-${Math.floor(1000 + Math.random() * 9000)}`,
    student_name: '',
    age: 21,
    gender: 'Male',
    degree: 'B.E.',
    year_of_study: '4th Year',
    department: 'AI & ML',
    cgpa: 7.5,
    attendance_percentage: 85.0,
    backlogs: 0,
    aptitude_score: 70.0,
    technical_skills: 75.0,
    communication_skills: 70.0,
    internship_completed: 'Yes',
    preferred_job_role: 'Machine Learning Engineer',
    preferred_industry: 'Product & FinTech'
  });

  const [isSubmitting, setIsSubmitting] = useState(false);
  const [feedback, setFeedback] = useState(null);
  const [lastPrediction, setLastPrediction] = useState(null);
  const [showDossier, setShowDossier] = useState(false);

  const departments = ['AI & ML', 'AI & DS', 'Cyber Security'];
  const genders = ['Male', 'Female', 'Other'];
  const roles = [
    'Machine Learning Engineer', 
    'Data Scientist', 
    'Cybersecurity Analyst',
    'AI Research Associate',
    'Cloud Solutions Architect', 
    'Full Stack Developer',
    'Data Engineer',
    'Security Operations Specialist'
  ];
  const industries = [
    'Product & FinTech', 
    'Enterprise Software', 
    'Healthcare & Biotech',
    'Cybersecurity Services', 
    'Autonomous Systems & Robotics', 
    'Cloud Infrastructure'
  ];

  const handleChange = (e) => {
    const { name, value } = e.target;
    setFormData(prev => ({ ...prev, [name]: value }));
  };

  const handleSliderChange = (name, val) => {
    setFormData(prev => ({ ...prev, [name]: parseFloat(val) }));
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setIsSubmitting(true);
    setFeedback(null);

    // Validation
    if (!formData.student_name.trim()) {
      setFeedback({ type: 'error', message: 'Student Name is required.' });
      setIsSubmitting(false);
      return;
    }

    if (formData.cgpa < 0 || formData.cgpa > 10) {
      setFeedback({ type: 'error', message: 'CGPA must be between 0.0 and 10.0' });
      setIsSubmitting(false);
      return;
    }

    try {
      const res = await apiService.registerStudent({
        ...formData,
        age: parseInt(formData.age),
        cgpa: parseFloat(formData.cgpa),
        attendance_percentage: parseFloat(formData.attendance_percentage),
        backlogs: parseInt(formData.backlogs),
        aptitude_score: parseFloat(formData.aptitude_score),
        technical_skills: parseFloat(formData.technical_skills),
        communication_skills: parseFloat(formData.communication_skills)
      });

      setLastPrediction(res.prediction_details);
      setFeedback({ 
        type: 'success', 
        message: `Student ${formData.student_name} (${formData.student_id}) successfully registered! Machine Learning Placement Prediction evaluated.` 
      });
    } catch (err) {
      setFeedback({ type: 'error', message: err.message || 'Failed to register student' });
    } finally {
      setIsSubmitting(false);
    }
  };

  return (
    <div className="p-4 lg:p-8 max-w-5xl mx-auto space-y-8 animate-fadeIn">
      {/* Title Header */}
      <div className="space-y-1">
        <div className="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-indigo-50 dark:bg-indigo-950/60 border border-indigo-200 dark:border-indigo-800 text-indigo-700 dark:text-indigo-300 text-xs font-semibold">
          <UserPlus className="w-3.5 h-3.5" />
          <span>Institutional Registration & ML Classification</span>
        </div>
        <h2 className="text-2xl lg:text-3xl font-extrabold text-slate-900 dark:text-white tracking-tight">
          Register Student Candidate
        </h2>
        <p className="text-sm text-slate-500 dark:text-slate-400">
          Enroll a student record into the placement database and immediately calculate Random Forest predictive readiness.
        </p>
      </div>

      {feedback && (
        <div className={`p-4 rounded-2xl border flex items-start justify-between gap-4 text-xs ${
          feedback.type === 'success' 
            ? 'bg-emerald-50 dark:bg-emerald-950/40 border-emerald-200 dark:border-emerald-800 text-emerald-800 dark:text-emerald-200'
            : 'bg-rose-50 dark:bg-rose-950/40 border-rose-200 dark:border-rose-800 text-rose-800 dark:text-rose-200'
        }`}>
          <div className="flex items-center gap-3">
            {feedback.type === 'success' ? <CheckCircle2 className="w-5 h-5 text-emerald-600 shrink-0" /> : <AlertCircle className="w-5 h-5 text-rose-600 shrink-0" />}
            <div>
              <p className="font-bold">{feedback.message}</p>
              {feedback.type === 'success' && lastPrediction && (
                <p className="mt-1 text-[11px] opacity-90">
                  Predicted Outcome: <strong>{lastPrediction.prediction}</strong> ({lastPrediction.placement_readiness_score}% Placement Readiness Score)
                </p>
              )}
            </div>
          </div>
          {feedback.type === 'success' && (
            <div className="flex items-center gap-2">
              <button
                type="button"
                onClick={() => setShowDossier(true)}
                className="px-3 py-1.5 rounded-lg bg-emerald-600 hover:bg-emerald-700 text-white font-semibold transition-colors shrink-0"
              >
                View ML Report
              </button>
              <button
                type="button"
                onClick={() => setActiveTab('records')}
                className="px-3 py-1.5 rounded-lg bg-white/20 hover:bg-white/30 text-emerald-900 dark:text-emerald-100 font-semibold transition-colors shrink-0"
              >
                Go to Records
              </button>
            </div>
          )}
        </div>
      )}

      {/* Registration Form */}
      <form onSubmit={handleSubmit} className="space-y-8">
        {/* Section 1: Personal Information */}
        <div className="rounded-2xl bg-white dark:bg-slate-900 border border-slate-200/80 dark:border-slate-800 p-6 shadow-sm space-y-4">
          <div className="flex items-center gap-2.5 pb-3 border-b border-slate-100 dark:border-slate-800 text-slate-900 dark:text-white font-bold text-sm">
            <GraduationCap className="w-5 h-5 text-indigo-600" />
            <span>1. Personal & Institutional Information</span>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
            <div>
              <label className="block text-xs font-semibold text-slate-700 dark:text-slate-300 mb-1">
                Student ID <span className="text-rose-500">*</span>
              </label>
              <input
                type="text"
                name="student_id"
                required
                value={formData.student_id}
                onChange={handleChange}
                placeholder="SIET-2026-AIML-001"
                className="w-full px-3.5 py-2 rounded-xl bg-slate-50 dark:bg-slate-800/80 border border-slate-200 dark:border-slate-700 text-xs font-mono text-slate-900 dark:text-white focus:ring-2 focus:ring-indigo-500 outline-none"
              />
            </div>

            <div className="md:col-span-2">
              <label className="block text-xs font-semibold text-slate-700 dark:text-slate-300 mb-1">
                Student Full Name <span className="text-rose-500">*</span>
              </label>
              <input
                type="text"
                name="student_name"
                required
                value={formData.student_name}
                onChange={handleChange}
                placeholder="e.g. Aarav Sharma"
                className="w-full px-3.5 py-2 rounded-xl bg-slate-50 dark:bg-slate-800/80 border border-slate-200 dark:border-slate-700 text-xs text-slate-900 dark:text-white focus:ring-2 focus:ring-indigo-500 outline-none"
              />
            </div>

            <div>
              <label className="block text-xs font-semibold text-slate-700 dark:text-slate-300 mb-1">
                Age
              </label>
              <input
                type="number"
                name="age"
                min="18"
                max="30"
                value={formData.age}
                onChange={handleChange}
                className="w-full px-3.5 py-2 rounded-xl bg-slate-50 dark:bg-slate-800/80 border border-slate-200 dark:border-slate-700 text-xs text-slate-900 dark:text-white focus:ring-2 focus:ring-indigo-500 outline-none"
              />
            </div>

            <div>
              <label className="block text-xs font-semibold text-slate-700 dark:text-slate-300 mb-1">
                Gender
              </label>
              <select
                name="gender"
                value={formData.gender}
                onChange={handleChange}
                className="w-full px-3.5 py-2 rounded-xl bg-slate-50 dark:bg-slate-800/80 border border-slate-200 dark:border-slate-700 text-xs text-slate-900 dark:text-white focus:ring-2 focus:ring-indigo-500 outline-none"
              >
                {genders.map(g => <option key={g} value={g}>{g}</option>)}
              </select>
            </div>

            <div>
              <label className="block text-xs font-semibold text-slate-700 dark:text-slate-300 mb-1">
                Department / Branch <span className="text-rose-500">*</span>
              </label>
              <select
                name="department"
                value={formData.department}
                onChange={handleChange}
                className="w-full px-3.5 py-2 rounded-xl bg-slate-50 dark:bg-slate-800/80 border border-slate-200 dark:border-slate-700 text-xs font-semibold text-indigo-600 dark:text-indigo-400 focus:ring-2 focus:ring-indigo-500 outline-none"
              >
                {departments.map(d => <option key={d} value={d}>{d}</option>)}
              </select>
            </div>

            <div>
              <label className="block text-xs font-semibold text-slate-700 dark:text-slate-300 mb-1">
                Degree
              </label>
              <input
                type="text"
                name="degree"
                value={formData.degree}
                onChange={handleChange}
                className="w-full px-3.5 py-2 rounded-xl bg-slate-50 dark:bg-slate-800/80 border border-slate-200 dark:border-slate-700 text-xs text-slate-900 dark:text-white focus:ring-2 focus:ring-indigo-500 outline-none"
              />
            </div>

            <div>
              <label className="block text-xs font-semibold text-slate-700 dark:text-slate-300 mb-1">
                Year of Study
              </label>
              <input
                type="text"
                name="year_of_study"
                value={formData.year_of_study}
                onChange={handleChange}
                className="w-full px-3.5 py-2 rounded-xl bg-slate-50 dark:bg-slate-800/80 border border-slate-200 dark:border-slate-700 text-xs text-slate-900 dark:text-white focus:ring-2 focus:ring-indigo-500 outline-none"
              />
            </div>
          </div>
        </div>

        {/* Section 2: Academic Information */}
        <div className="rounded-2xl bg-white dark:bg-slate-900 border border-slate-200/80 dark:border-slate-800 p-6 shadow-sm space-y-4">
          <div className="flex items-center gap-2.5 pb-3 border-b border-slate-100 dark:border-slate-800 text-slate-900 dark:text-white font-bold text-sm">
            <BookOpen className="w-5 h-5 text-indigo-600" />
            <span>2. Academic Metrics</span>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
            <div>
              <div className="flex justify-between items-center mb-1">
                <label className="text-xs font-semibold text-slate-700 dark:text-slate-300">
                  Cumulative CGPA (0 - 10.0) <span className="text-rose-500">*</span>
                </label>
                <span className="text-sm font-extrabold text-indigo-600 dark:text-indigo-400">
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
              <p className="text-[11px] text-slate-400 mt-1">Core ML Feature 1 (46.2% Model Importance)</p>
            </div>

            <div>
              <div className="flex justify-between items-center mb-1">
                <label className="text-xs font-semibold text-slate-700 dark:text-slate-300">
                  Attendance Percentage (%)
                </label>
                <span className="text-sm font-extrabold text-slate-900 dark:text-white">
                  {formData.attendance_percentage}%
                </span>
              </div>
              <input
                type="range"
                min="50"
                max="100"
                step="1"
                value={formData.attendance_percentage}
                onChange={(e) => handleSliderChange('attendance_percentage', e.target.value)}
                className="w-full h-2 bg-slate-200 dark:bg-slate-700 rounded-lg appearance-none cursor-pointer accent-cyan-500"
              />
              <p className="text-[11px] text-slate-400 mt-1">Institution standard cutoff: 75%</p>
            </div>

            <div>
              <label className="block text-xs font-semibold text-slate-700 dark:text-slate-300 mb-1">
                Number of Active Backlogs
              </label>
              <input
                type="number"
                min="0"
                max="10"
                name="backlogs"
                value={formData.backlogs}
                onChange={handleChange}
                className="w-full px-3.5 py-2 rounded-xl bg-slate-50 dark:bg-slate-800/80 border border-slate-200 dark:border-slate-700 text-xs text-slate-900 dark:text-white focus:ring-2 focus:ring-indigo-500 outline-none"
              />
              <p className="text-[11px] text-slate-400 mt-1">Placement criteria generally requires 0 backlogs</p>
            </div>
          </div>
        </div>

        {/* Section 3: Skill Information (Mandatory ML Features) */}
        <div className="rounded-2xl bg-white dark:bg-slate-900 border border-slate-200/80 dark:border-slate-800 p-6 shadow-sm space-y-4">
          <div className="flex items-center gap-2.5 pb-3 border-b border-slate-100 dark:border-slate-800 text-slate-900 dark:text-white font-bold text-sm">
            <Brain className="w-5 h-5 text-indigo-600" />
            <span>3. Skill Information (Machine Learning Diagnostic Features)</span>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
            <div>
              <div className="flex justify-between items-center mb-1">
                <label className="text-xs font-semibold text-slate-700 dark:text-slate-300">
                  Aptitude Score (0 - 100) <span className="text-rose-500">*</span>
                </label>
                <span className="text-sm font-extrabold text-indigo-600 dark:text-indigo-400">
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
                className="w-full h-2 bg-slate-200 dark:bg-slate-700 rounded-lg appearance-none cursor-pointer accent-indigo-600"
              />
              <p className="text-[11px] text-slate-400 mt-1">Core ML Feature 2 (18.6% Model Importance)</p>
            </div>

            <div>
              <div className="flex justify-between items-center mb-1">
                <label className="text-xs font-semibold text-slate-700 dark:text-slate-300">
                  Technical Skills (0 - 100) <span className="text-rose-500">*</span>
                </label>
                <span className="text-sm font-extrabold text-cyan-600 dark:text-cyan-400">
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
                className="w-full h-2 bg-slate-200 dark:bg-slate-700 rounded-lg appearance-none cursor-pointer accent-cyan-500"
              />
              <p className="text-[11px] text-slate-400 mt-1">Core ML Feature 3 (21.3% Model Importance)</p>
            </div>

            <div>
              <div className="flex justify-between items-center mb-1">
                <label className="text-xs font-semibold text-slate-700 dark:text-slate-300">
                  Communication Skills (0 - 100) <span className="text-rose-500">*</span>
                </label>
                <span className="text-sm font-extrabold text-purple-600 dark:text-purple-400">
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
              <p className="text-[11px] text-slate-400 mt-1">Core ML Feature 4 (13.9% Model Importance)</p>
            </div>
          </div>
        </div>

        {/* Section 4: Additional Information */}
        <div className="rounded-2xl bg-white dark:bg-slate-900 border border-slate-200/80 dark:border-slate-800 p-6 shadow-sm space-y-4">
          <div className="flex items-center gap-2.5 pb-3 border-b border-slate-100 dark:border-slate-800 text-slate-900 dark:text-white font-bold text-sm">
            <Briefcase className="w-5 h-5 text-indigo-600" />
            <span>4. Internship & Career Preferences</span>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
            <div>
              <label className="block text-xs font-semibold text-slate-700 dark:text-slate-300 mb-1">
                Internship Completed
              </label>
              <select
                name="internship_completed"
                value={formData.internship_completed}
                onChange={handleChange}
                className="w-full px-3.5 py-2 rounded-xl bg-slate-50 dark:bg-slate-800/80 border border-slate-200 dark:border-slate-700 text-xs text-slate-900 dark:text-white focus:ring-2 focus:ring-indigo-500 outline-none"
              >
                <option value="Yes">Yes (Industry Verified)</option>
                <option value="No">No</option>
              </select>
            </div>

            <div>
              <label className="block text-xs font-semibold text-slate-700 dark:text-slate-300 mb-1">
                Preferred Job Role
              </label>
              <select
                name="preferred_job_role"
                value={formData.preferred_job_role}
                onChange={handleChange}
                className="w-full px-3.5 py-2 rounded-xl bg-slate-50 dark:bg-slate-800/80 border border-slate-200 dark:border-slate-700 text-xs text-slate-900 dark:text-white focus:ring-2 focus:ring-indigo-500 outline-none"
              >
                {roles.map(r => <option key={r} value={r}>{r}</option>)}
              </select>
            </div>

            <div>
              <label className="block text-xs font-semibold text-slate-700 dark:text-slate-300 mb-1">
                Preferred Industry
              </label>
              <select
                name="preferred_industry"
                value={formData.preferred_industry}
                onChange={handleChange}
                className="w-full px-3.5 py-2 rounded-xl bg-slate-50 dark:bg-slate-800/80 border border-slate-200 dark:border-slate-700 text-xs text-slate-900 dark:text-white focus:ring-2 focus:ring-indigo-500 outline-none"
              >
                {industries.map(ind => <option key={ind} value={ind}>{ind}</option>)}
              </select>
            </div>
          </div>
        </div>

        {/* Submit Button */}
        <div className="flex items-center justify-end gap-4">
          <button
            type="submit"
            disabled={isSubmitting}
            className="px-6 py-3 rounded-xl bg-gradient-to-r from-indigo-600 to-cyan-600 hover:from-indigo-700 hover:to-cyan-700 text-white font-bold text-sm shadow-xl shadow-indigo-600/25 flex items-center gap-2 transition-all"
          >
            {isSubmitting ? (
              <>
                <span className="w-4 h-4 border-2 border-white/30 border-t-white rounded-full animate-spin" />
                <span>Evaluating ML Placement Model...</span>
              </>
            ) : (
              <>
                <Sparkles className="w-4 h-4" />
                <span>Register Student & Generate ML Prediction</span>
              </>
            )}
          </button>
        </div>
      </form>

      {/* Prediction Report Modal */}
      {showDossier && lastPrediction && (
        <PredictionReportModal
          result={lastPrediction}
          student={formData}
          isOpen={showDossier}
          onClose={() => setShowDossier(false)}
        />
      )}
    </div>
  );
}
