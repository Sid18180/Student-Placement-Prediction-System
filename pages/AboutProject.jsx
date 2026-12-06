import React from 'react';
import { 
  Info, 
  GraduationCap, 
  Layers, 
  BrainCircuit, 
  CheckCircle2, 
  Cpu, 
  ShieldCheck, 
  Workflow, 
  GitBranch, 
  FileCode2,
  Terminal,
  Database
} from 'lucide-react';

export default function AboutProject() {
  return (
    <div className="p-4 lg:p-8 space-y-8 animate-fadeIn max-w-5xl mx-auto">
      {/* Institutional Hero Banner */}
      <div className="relative overflow-hidden rounded-3xl bg-gradient-to-r from-slate-900 via-indigo-950 to-slate-900 text-white p-6 lg:p-10 shadow-xl border border-slate-800">
        <div className="space-y-4 max-w-3xl">
          <div className="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-indigo-500/20 border border-indigo-400/30 text-indigo-300 text-xs font-semibold">
            <GraduationCap className="w-4 h-4" />
            <span>Final Year Capstone Project Dossier</span>
          </div>

          <h1 className="text-2xl lg:text-4xl font-extrabold tracking-tight">
            Student Performance & Placement Prediction System Using Machine Learning
          </h1>

          <div className="grid grid-cols-1 sm:grid-cols-3 gap-3 pt-2 text-xs text-slate-300">
            <div className="p-3 rounded-xl bg-white/10 border border-white/10">
              <span className="text-slate-400 block text-[10px] uppercase font-bold">Institution</span>
              <strong className="text-white">Shridevi Institute of Engineering & Technology, Tumkur</strong>
            </div>
            <div className="p-3 rounded-xl bg-white/10 border border-white/10">
              <span className="text-slate-400 block text-[10px] uppercase font-bold">Department</span>
              <strong className="text-white">Artificial Intelligence & Machine Learning</strong>
            </div>
            <div className="p-3 rounded-xl bg-white/10 border border-white/10">
              <span className="text-slate-400 block text-[10px] uppercase font-bold">Academic Year</span>
              <strong className="text-white">2026–2027</strong>
            </div>
          </div>
        </div>
      </div>

      {/* 1. Project Objectives */}
      <div className="rounded-2xl bg-white dark:bg-slate-900 border border-slate-200/80 dark:border-slate-800 p-6 shadow-sm space-y-4">
        <div className="flex items-center gap-2.5 pb-3 border-b border-slate-100 dark:border-slate-800 text-slate-900 dark:text-white font-bold text-sm">
          <CheckCircle2 className="w-5 h-5 text-indigo-600" />
          <span>Project Objectives & Motivation</span>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-2 gap-4 text-xs">
          <div className="p-4 rounded-xl bg-slate-50 dark:bg-slate-800/40 border border-slate-100 dark:border-slate-800 space-y-1.5">
            <strong className="text-slate-900 dark:text-white block text-sm">1. Early Predictive Identification</strong>
            <p className="text-slate-600 dark:text-slate-400 leading-relaxed">
              Identify students at risk of non-placement early in their 3rd and 4th years, allowing academic counselors and placement officers to intervene proactively before recruitment drives commence.
            </p>
          </div>

          <div className="p-4 rounded-xl bg-slate-50 dark:bg-slate-800/40 border border-slate-100 dark:border-slate-800 space-y-1.5">
            <strong className="text-slate-900 dark:text-white block text-sm">2. Rigorous 4-Feature Empirical Modeling</strong>
            <p className="text-slate-600 dark:text-slate-400 leading-relaxed">
              Eliminate arbitrary guesswork by standardizing classification on 4 core, measurable dimensions: CGPA, Aptitude, Technical Skills, and Communication Skills using Random Forest algorithms.
            </p>
          </div>

          <div className="p-4 rounded-xl bg-slate-50 dark:bg-slate-800/40 border border-slate-100 dark:border-slate-800 space-y-1.5">
            <strong className="text-slate-900 dark:text-white block text-sm">3. Actionable AI Recommendations</strong>
            <p className="text-slate-600 dark:text-slate-400 leading-relaxed">
              Deliver personalized, rule-grounded improvement roadmaps rather than unhelpful raw probabilities, guiding students with concrete tasks in DSA, aptitude drills, and mock interviews.
            </p>
          </div>

          <div className="p-4 rounded-xl bg-slate-50 dark:bg-slate-800/40 border border-slate-100 dark:border-slate-800 space-y-1.5">
            <strong className="text-slate-900 dark:text-white block text-sm">4. Enterprise-Grade SaaS Architecture</strong>
            <p className="text-slate-600 dark:text-slate-400 leading-relaxed">
              Deliver a modern, responsive, institutional portal with dark/light theming, SQLite persistence, instant PDF dossiers, and departmental performance benchmarking.
            </p>
          </div>
        </div>
      </div>

      {/* 2. Technologies Used */}
      <div className="rounded-2xl bg-white dark:bg-slate-900 border border-slate-200/80 dark:border-slate-800 p-6 shadow-sm space-y-4">
        <div className="flex items-center gap-2.5 pb-3 border-b border-slate-100 dark:border-slate-800 text-slate-900 dark:text-white font-bold text-sm">
          <Cpu className="w-5 h-5 text-indigo-600" />
          <span>Complete Technology Stack</span>
        </div>

        <div className="grid grid-cols-2 sm:grid-cols-4 gap-4 text-xs">
          <div className="p-3.5 rounded-xl border border-slate-100 dark:border-slate-800 bg-slate-50/50 dark:bg-slate-800/30">
            <div className="font-bold text-indigo-600 dark:text-indigo-400 mb-1">Frontend Layer</div>
            <p className="text-slate-800 dark:text-slate-200 font-semibold">React.js 18</p>
            <p className="text-slate-400 text-[11px] mt-0.5">Component-driven architecture, modular state</p>
          </div>

          <div className="p-3.5 rounded-xl border border-slate-100 dark:border-slate-800 bg-slate-50/50 dark:bg-slate-800/30">
            <div className="font-bold text-cyan-600 dark:text-cyan-400 mb-1">UI & Styling</div>
            <p className="text-slate-800 dark:text-slate-200 font-semibold">Tailwind CSS & Lucide</p>
            <p className="text-slate-400 text-[11px] mt-0.5">Responsive SaaS layout, glassmorphism, dark/light mode</p>
          </div>

          <div className="p-3.5 rounded-xl border border-slate-100 dark:border-slate-800 bg-slate-50/50 dark:bg-slate-800/30">
            <div className="font-bold text-purple-600 dark:text-purple-400 mb-1">Backend Server</div>
            <p className="text-slate-800 dark:text-slate-200 font-semibold">Python Flask REST API</p>
            <p className="text-slate-400 text-[11px] mt-0.5">Modular endpoints, native CORS, JSON serialization</p>
          </div>

          <div className="p-3.5 rounded-xl border border-slate-100 dark:border-slate-800 bg-slate-50/50 dark:bg-slate-800/30">
            <div className="font-bold text-emerald-600 dark:text-emerald-400 mb-1">Machine Learning</div>
            <p className="text-slate-800 dark:text-slate-200 font-semibold">Scikit-learn & Joblib</p>
            <p className="text-slate-400 text-[11px] mt-0.5">Random Forest Classifier, Pandas, NumPy, SQLite</p>
          </div>
        </div>
      </div>

      {/* 3. Methodology & Workflow */}
      <div className="rounded-2xl bg-white dark:bg-slate-900 border border-slate-200/80 dark:border-slate-800 p-6 shadow-sm space-y-4">
        <div className="flex items-center gap-2.5 pb-3 border-b border-slate-100 dark:border-slate-800 text-slate-900 dark:text-white font-bold text-sm">
          <Workflow className="w-5 h-5 text-indigo-600" />
          <span>Methodology & Machine Learning Pipeline</span>
        </div>

        <div className="space-y-3 text-xs">
          <div className="flex gap-4 p-3.5 rounded-xl bg-slate-50 dark:bg-slate-800/40 border border-slate-100 dark:border-slate-800">
            <div className="w-8 h-8 rounded-lg bg-indigo-600 text-white font-bold flex items-center justify-center shrink-0">
              1
            </div>
            <div>
              <h4 className="font-bold text-slate-900 dark:text-white">Data Ingestion & Calibration</h4>
              <p className="text-slate-600 dark:text-slate-400 mt-0.5 leading-relaxed">
                Collection of student profiles across AI & ML, AI & DS, and Cyber Security. Data contains continuous variables (CGPA, Aptitude, Technical, Communication) and categorical metadata (Department, Internships, Preferred Role).
              </p>
            </div>
          </div>

          <div className="flex gap-4 p-3.5 rounded-xl bg-slate-50 dark:bg-slate-800/40 border border-slate-100 dark:border-slate-800">
            <div className="w-8 h-8 rounded-lg bg-cyan-600 text-white font-bold flex items-center justify-center shrink-0">
              2
            </div>
            <div>
              <h4 className="font-bold text-slate-900 dark:text-white">Feature Extraction & Stratified Partitioning</h4>
              <p className="text-slate-600 dark:text-slate-400 mt-0.5 leading-relaxed">
                Isolation of the exact 4 mandatory input dimensions: CGPA, Aptitude Score, Technical Skills, and Communication Skills. The dataset is partitioned into an 80% training set and 20% holdout testing set with class stratification.
              </p>
            </div>
          </div>

          <div className="flex gap-4 p-3.5 rounded-xl bg-slate-50 dark:bg-slate-800/40 border border-slate-100 dark:border-slate-800">
            <div className="w-8 h-8 rounded-lg bg-purple-600 text-white font-bold flex items-center justify-center shrink-0">
              3
            </div>
            <div>
              <h4 className="font-bold text-slate-900 dark:text-white">Random Forest Ensemble Training</h4>
              <p className="text-slate-600 dark:text-slate-400 mt-0.5 leading-relaxed">
                Training 120 decision trees with balanced class weights, Gini impurity splitting, and maximum depth restriction to avoid overfitting while maximizing generalization on real-world placement criteria.
              </p>
            </div>
          </div>

          <div className="flex gap-4 p-3.5 rounded-xl bg-slate-50 dark:bg-slate-800/40 border border-slate-100 dark:border-slate-800">
            <div className="w-8 h-8 rounded-lg bg-emerald-600 text-white font-bold flex items-center justify-center shrink-0">
              4
            </div>
            <div>
              <h4 className="font-bold text-slate-900 dark:text-white">Model Evaluation & Recommendation Synthesis</h4>
              <p className="text-slate-600 dark:text-slate-400 mt-0.5 leading-relaxed">
                Empirical evaluation across Accuracy, Precision, Recall, F1-Score, and Confusion Matrix. The inference engine outputs classification verdicts, placement readiness indices, and personalized remediation roadmaps.
              </p>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
