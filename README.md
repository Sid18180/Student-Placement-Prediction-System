# Student Performance & Placement Prediction System Using Machine Learning

[![Python 3.11](https://img.shields.io/badge/Python-3.11-3776AB.svg?logo=python&logoColor=white)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-REST%20API-000000.svg?logo=flask&logoColor=white)](https://flask.palletsprojects.com/)
[![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-Random%20Forest-F7931E.svg?logo=scikit-learn&logoColor=white)](https://scikit-learn.org/)
[![React 18](https://img.shields.io/badge/React-18-61DAFB.svg?logo=react&logoColor=black)](https://react.dev/)
[![Tailwind CSS](https://img.shields.io/badge/Tailwind-CSS%20v3-38B2AC.svg?logo=tailwind-css&logoColor=white)](https://tailwindcss.com/)
[![SQLite](https://img.shields.io/badge/SQLite-Database-003B57.svg?logo=sqlite&logoColor=white)](https://www.sqlite.org/)

---

## 🏛️ Project Details

- **Project Title:** Student Performance & Placement Prediction System Using Machine Learning
- **Institution:** Shridevi Institute of Engineering and Technology, Tumkur
- **Department:** Artificial Intelligence and Machine Learning
- **Academic Year:** 2026–2027
- **Target Degrees:** Bachelor of Engineering (B.E. / B.Tech)
- **Target Departments:** AI & ML, AI & DS, Cyber Security

---

## 📌 Executive Overview

The **Student Performance & Placement Prediction System** is a modern, enterprise-grade educational SaaS platform designed for university academic departments and career guidance / placement cells.

Rather than relying on speculative estimates, the system combines **supervised machine learning (Random Forest Classifier)** with institutional academic policies to evaluate students on **4 core diagnostic dimensions**:

1. **CGPA (Cumulative Grade Point Average, 0.0 – 10.0)**
2. **Aptitude Score (Quantitative, Analytical & Logical Reasoning, 0 – 100)**
3. **Technical Skills (Programming, Data Structures, Algorithms & System Design, 0 – 100)**
4. **Communication Skills (Verbal Articulation, Fluency & HR Interview Preparedness, 0 – 100)**

In addition to predicting placement outcomes, the platform generates a **Placement Readiness Score (0 – 100%)**, diagnostic performance tiers, and **actionable, explainable AI improvement blueprints** that guide students on clearing active backlogs, practicing timed aptitude sets, elevating technical GitHub portfolios, and rehearsing behavioral STAR interview techniques.

---

## 🚀 Key Features

### 1. Modern SaaS UI/UX Design
- Clean white and soft blue backgrounds with navy blue (`#0f172a`), violet (`#6366f1`), and cyan (`#06b6d4`) accents.
- Modern typography using **Plus Jakarta Sans** and **JetBrains Mono**.
- Subtle glassmorphism cards with smooth hover animations and rounded corners (`rounded-2xl`).
- Built-in **Dark Mode / Light Mode** toggle with persistent user preference.
- Fully responsive sidebar navigation for desktop, tablet, and mobile devices.

### 2. Comprehensive Home Dashboard
- **6 KPI Metric Cards:** Total Students, Placement Eligible (CGPA ≥ 6.5 & 0 backlogs), Predicted Placement Rate, Average CGPA, Average Attendance %, and Students Requiring Support.
- **6 Interactive Data Visualizations:**
  1. *Placement vs. Non-Placement Distribution* (Pie / Radial gauge)
  2. *Department-wise Placement Performance* (Comparative bar chart across AI & ML, AI & DS, Cyber Security)
  3. *CGPA Distribution Chart* (<6.0, 6.0–6.9, 7.0–7.9, 8.0–8.9, ≥9.0)
  4. *Skills Performance Benchmarks* (Placed vs. Unplaced skill averages vs. corporate targets)
  5. *Student Performance Trends Table* (Decile analysis across CGPA bands)
  6. *Placement Readiness Overview* (Exceptional, Ready, Moderate, At-Risk)
- Seeded with realistic sample data clearly labeled as **Demo Sample Data**.

### 3. Student Registration & Profiling
- **Personal Information:** Student ID, Full Name, Age, Gender, Degree, Year of Study, Department (`AI & ML`, `AI & DS`, `Cyber Security`).
- **Academic Metrics:** CGPA, Attendance %, Active Backlogs.
- **Skill Metrics:** Aptitude Score (0–100), Technical Skills (0–100), Communication Skills (0–100).
- **Career Preferences:** Internship Completed (Yes/No), Preferred Job Role, Preferred Industry.
- Input validation, instant placement evaluation, and direct SQLite database persistence.

### 4. Machine Learning Prediction Module
- Evaluates inputs in the exact required order:
  `[CGPA, Aptitude Score, Technical Skills, Communication Skills]`
- **Official Verdict Messages:**
  - Placed: *"Congratulations! You have strong placement potential."*
  - Not Placed: *"Your placement journey is still in progress. Focus on improving your skills and academic performance."*
- **Diagnostic Breakdown:**
  - Academic Performance Level (Outstanding, Proficient, Moderate, Critical Attention)
  - Technical Skills Assessment (Advanced, Competent, Foundational, Needs Upskilling)
  - Communication Skills Assessment (Fluent, Professional, Developing, Requires Practice)
- **Scientific Disclaimer:** Clarifies that machine learning probabilities provide guidance and do not guarantee real-world recruitment offers.

### 5. Institutional & Skills Gap Analytics
- Department-wise comparisons of placement rates, average CGPA, and technical ratings.
- **Skills Gap Analysis:** Benchmarking cohort averages against corporate recruiting thresholds (e.g. Technical Target: 72.0, Aptitude: 70.0, Communication: 68.0).
- Preferred Job Role distributions and gender placement diversity tracking.
- One-click CSV export of analytics metrics.

### 6. Student Management Directory
- Real-time search by name, student ID, or preferred job role.
- Department filter (`AI & ML`, `AI & DS`, `Cyber Security`).
- Placement status filter (`Placed`, `Not Placed / In Progress`).
- Profile detail viewer modal.
- In-place student record editor with automatic ML re-evaluation.
- Delete student records with confirmation dialog.
- Export all student records to CSV format.

### 7. Empirical Model Diagnostics
- **Genuine Evaluation Results** calculated directly from the test split:
  - **Accuracy:** ~78.67%
  - **Precision:** ~77.98%
  - **Recall:** ~82.91%
  - **F1-Score:** ~80.37%
  - **ROC AUC:** ~0.8657
- **Confusion Matrix Matrix:** True Negatives (105), False Positives (37), False Negatives (27), True Positives (131).
- **Feature Importances:** CGPA (46.2%), Technical Skills (21.3%), Aptitude Score (18.6%), Communication Skills (13.9%).
- One-click **Retrain Model** endpoint that re-fits the Random Forest on demand.

### 8. Professional Reporting & Export
- Formatted **Institutional Placement Dossier PDF** with printable styles (`@media print` and print dialog).
- CSV export for both the student directory and departmental analytics.

---

## 📁 Project Structure

```text
student-placement-predictor/
├── backend/
│   ├── app.py                      # Flask REST API & static web server
│   ├── generate_dataset_and_train.py # Dataset calibration & ML model training
│   ├── test_system.py              # Automated 10-point test verification suite
│   ├── database/
│   │   └── db.py                   # SQLite schema, connections & seed data
│   └── services/
│       ├── ml_service.py           # Random Forest inference & recommendation engine
│       └── analytics_service.py    # KPIs, skills gap & department statistics
├── frontend/
│   ├── package.json                # Vite + React package definition
│   ├── index.html                  # Vite developer entrypoint
│   ├── dist/
│   │   └── index.html              # Standalone production React 18 SPA (served by Flask)
│   └── src/
│       ├── components/
│       │   ├── Sidebar.jsx         # Professional collapsible navigation
│       │   ├── Navbar.jsx          # Topbar with dark/light mode & health pill
│       │   ├── StatCard.jsx        # Rounded KPI statistics cards
│       │   ├── StudentModal.jsx    # Profile viewer & editor modal
│       │   └── PredictionReportModal.jsx # Printable PDF placement dossier
│       ├── pages/
│       │   ├── Dashboard.jsx       # 6 KPI cards & 6 visualization sections
│       │   ├── RegisterStudent.jsx # Student registration form & instant ML preview
│       │   ├── StudentRecords.jsx  # Student directory, search, filter & CSV export
│       │   ├── PlacementPrediction.jsx # 4-feature prediction module & history
│       │   ├── StudentAnalytics.jsx# Skills gap analysis & department metrics
│       │   ├── ModelPerformance.jsx# Confusion matrix & feature importances
│       │   └── AboutProject.jsx    # Institutional details & methodology
│       ├── services/
│       │   └── api.js              # REST client wrapper for Flask endpoints
│       ├── App.jsx                 # Main state & view switcher
│       ├── index.css               # Tailwind directives & print styles
│       └── main.jsx                # React root mount
├── datasets/
│   └── student_placement_dataset.csv # 1,500 calibrated student records
├── models/
│   ├── placement_rf_model.pkl      # Serialized Scikit-learn Random Forest model
│   └── model_metrics.json          # Actual test evaluation metrics & confusion matrix
├── database/
│   └── placement_system.db         # SQLite persistent database
├── components/                     # Root component mirrors
├── pages/                          # Root page mirrors
├── services/                       # Root service mirrors
├── assets/                         # Graphic and design assets
├── run_app.bat                     # Windows batch one-click launcher
├── start_system.ps1                # PowerShell one-click launcher
├── requirements.txt                # Python backend dependencies
└── README.md                       # Comprehensive documentation
```

---

## ⚙️ Installation & Setup Instructions

### Prerequisites
- **Python 3.10+ or 3.11+** installed and added to `PATH`.
- Web browser (Chrome, Edge, Firefox, or Safari).

### Step 1: Open the Project Directory
```powershell
cd C:\Users\Admin\.gemini\antigravity\scratch\student-placement-predictor
```

### Step 2: Install Python Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Run the Application

#### Option A: Using the Windows Batch File (Recommended)
Double-click `run_app.bat` or run:
```cmd
run_app.bat
```

#### Option B: Using PowerShell
```powershell
.\start_system.ps1
```

#### Option C: Directly via Python
```bash
python backend/app.py
```

### Step 4: Open in Your Browser
Once the server starts, open your browser and go to:
👉 **`http://127.0.0.1:5000`**

---

## 🧪 Running the Verification Test Suite

To verify that all REST endpoints, the database, ML predictions, and static frontend serving function properly, run:

```powershell
cd backend
python test_system.py
```

**Output:**
```text
==================================================
RUNNING END-TO-END PLACEMENT PREDICTION TESTS
==================================================
[PASS] /api/health: Student Performance & Placement Prediction System Using Machine Learning
[PASS] /api/dashboard: Total Students=76, Eligible=44, Rate=48.7%
[PASS] /api/model/metrics: Accuracy=78.67%, F1=80.37%, AUC=0.8657
[PASS] /api/predict (High): Verdict='Placed', Readiness=90.1%, Msg='Congratulations! You have strong placement potential.'
[PASS] /api/predict (Low): Verdict='Not Placed', Readiness=33.1%, Msg='Your placement journey is still in progress. Focus on improving your skills and academic performance.'
[PASS] /api/students (POST): Successfully handled registration for Tanvi Bhat
[PASS] /api/students (GET filter): Found 16 placed AI & ML students
[PASS] /api/analytics: Evaluated 3 departments, 3 skill gaps
[PASS] /api/students/export: CSV file generated successfully
[PASS] GET /: React frontend served successfully
==================================================
ALL 10 VERIFICATION TESTS PASSED SUCCESSFULLY! 
==================================================
```

---

## 📊 REST API Reference

| Endpoint | Method | Description |
| :--- | :--- | :--- |
| `/api/health` | `GET` | System metadata, institution details, and engine status |
| `/api/dashboard` | `GET` | Aggregated KPIs, charts, distributions, and readiness buckets |
| `/api/students` | `GET` | List students with search, department, and status filters |
| `/api/students` | `POST` | Register a new student and calculate ML prediction |
| `/api/students/<id>` | `GET` | Retrieve student profile details |
| `/api/students/<id>` | `PUT` | Update student profile and recalculate ML prediction |
| `/api/students/<id>` | `DELETE` | Remove a student record from SQLite |
| `/api/students/export` | `GET` | Export all student records to CSV |
| `/api/predict` | `POST` | Generate Random Forest placement prediction on 4 core features |
| `/api/predictions/history` | `GET` | Retrieve history of recent ML predictions |
| `/api/predictions/history` | `DELETE`| Clear prediction history |
| `/api/model/metrics` | `GET` | Actual model metrics, confusion matrix, and feature importances |
| `/api/model/retrain` | `POST` | Trigger model retraining on dataset |
| `/api/analytics` | `GET` | Department comparisons, skills gaps, and career track statistics |
| `/` | `GET` | Serves the interactive React SaaS web application |

---

## 🎓 Academic Credit & Attribution

- **Institution:** Shridevi Institute of Engineering and Technology, Tumkur
- **Department:** Artificial Intelligence and Machine Learning
- **Academic Year:** 2026–2027
- Developed as a final-year B.E. AIML Capstone Project demonstrating full-stack engineering, machine learning pipelines, and predictive analytics in higher education.
