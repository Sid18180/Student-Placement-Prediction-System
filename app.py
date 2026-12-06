"""
Student Placement & Performance Prediction System
Complete End-to-End Educational Intelligence Platform
Provides:
1. Student Profile Data Entry Form
2. Dual AI Prediction: Academic Performance (Final CGPA) & Campus Placement (Tier + Salary LPA)
3. Early Warning Risk Assessment & Gap Analysis
4. Personalized Prescriptive Remediation Roadmap
5. Printable / Downloadable Student Evaluation Report
6. Batch Analytics, What-If Interventions & Benchmark Hub
"""

import os
import json
import joblib
import pandas as pd
import numpy as np
import streamlit as st
import plotly.express as px
import plotly.graph_objects as go

# Import local explainability module
import explainability

# ----------------- PAGE CONFIGURATION -----------------
st.set_page_config(
    page_title="EduPredict | Student Placement & Performance AI",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom Professional Styling
st.markdown("""
<style>
    .main-title {
        font-size: 2.2rem;
        font-weight: 800;
        color: #1E3A8A;
        margin-bottom: 0.2rem;
    }
    .sub-title {
        font-size: 1.05rem;
        color: #475569;
        margin-bottom: 1.5rem;
    }
    .form-section-header {
        font-size: 1.15rem;
        font-weight: 700;
        color: #1E293B;
        margin-top: 0.5rem;
        margin-bottom: 0.8rem;
        padding-bottom: 4px;
        border-bottom: 2px solid #E2E8F0;
    }
    .result-card {
        background: #FFFFFF;
        border-radius: 12px;
        padding: 18px;
        border: 1px solid #E2E8F0;
        box-shadow: 0 4px 6px -1px rgba(0,0,0,0.06), 0 2px 4px -1px rgba(0,0,0,0.04);
        text-align: center;
        transition: transform 0.2s ease;
    }
    .result-card:hover {
        transform: translateY(-2px);
    }
    .metric-title {
        font-size: 0.82rem;
        color: #64748B;
        text-transform: uppercase;
        font-weight: 700;
        letter-spacing: 0.05em;
        margin-bottom: 6px;
    }
    .metric-value-lg {
        font-size: 1.85rem;
        font-weight: 800;
        line-height: 1.2;
    }
    .metric-sub {
        font-size: 0.82rem;
        color: #94A3B8;
        margin-top: 4px;
    }
    .badge-dream {
        background-color: #EDE9FE;
        color: #6D28D9;
        font-weight: 700;
        padding: 6px 16px;
        border-radius: 20px;
        display: inline-block;
    }
    .badge-core {
        background-color: #DBEAFE;
        color: #1D4ED8;
        font-weight: 700;
        padding: 6px 16px;
        border-radius: 20px;
        display: inline-block;
    }
    .badge-mass {
        background-color: #FEF3C7;
        color: #B45309;
        font-weight: 700;
        padding: 6px 16px;
        border-radius: 20px;
        display: inline-block;
    }
    .badge-risk {
        background-color: #FEE2E2;
        color: #B91C1C;
        font-weight: 700;
        padding: 6px 16px;
        border-radius: 20px;
        display: inline-block;
    }
    .badge-safe {
        background-color: #DCFCE7;
        color: #15803D;
        font-weight: 700;
        padding: 6px 16px;
        border-radius: 20px;
        display: inline-block;
    }
    .rec-box {
        padding: 14px 18px;
        border-radius: 10px;
        margin-bottom: 12px;
        border-left: 6px solid;
    }
    .rec-critical {
        background-color: #FEF2F2;
        border-color: #DC2626;
        color: #991B1B;
    }
    .rec-high {
        background-color: #FFFBEB;
        border-color: #F59E0B;
        color: #92400E;
    }
    .rec-medium {
        background-color: #EFF6FF;
        border-color: #3B82F6;
        color: #1E40AF;
    }
    .rec-low {
        background-color: #F0FDF4;
        border-color: #10B981;
        color: #065F46;
    }
</style>
""", unsafe_allow_html=True)

# ----------------- CACHED ASSET LOADER -----------------
@st.cache_resource
def load_assets():
    base_dir = os.path.dirname(__file__)
    models_dir = os.path.join(base_dir, 'models')
    data_dir = os.path.join(base_dir, 'data')
    
    xgb_model = joblib.load(os.path.join(models_dir, 'best_xgboost_sem6.pkl'))
    rf_model = joblib.load(os.path.join(models_dir, 'best_rf_sem6.pkl'))
    voting_model = joblib.load(os.path.join(models_dir, 'best_voting_ensemble_sem6.pkl'))
    stacking_model = joblib.load(os.path.join(models_dir, 'best_stacking_ensemble_sem6.pkl'))
    salary_reg = joblib.load(os.path.join(models_dir, 'salary_regressor_sem6.pkl'))
    cgpa_reg = joblib.load(os.path.join(models_dir, 'cgpa_performance_regressor.pkl'))
    
    scaler = joblib.load(os.path.join(models_dir, 'scaler_sem6.pkl'))
    sem_models = joblib.load(os.path.join(models_dir, 'semester_models.pkl'))
    sem_scalers = joblib.load(os.path.join(models_dir, 'semester_scalers.pkl'))
    
    with open(os.path.join(models_dir, 'features_metadata.json'), 'r') as f:
        metadata = json.load(f)
        
    with open(os.path.join(models_dir, 'salary_regressor_metrics.json'), 'r') as f:
        salary_metrics = json.load(f)
        
    benchmark_df = pd.read_csv(os.path.join(models_dir, 'benchmark_metrics.csv'))
    progressive_df = pd.read_csv(os.path.join(models_dir, 'progressive_semester_metrics.csv'))
    feat_imp_df = pd.read_csv(os.path.join(models_dir, 'feature_importances.csv'))
    dataset_df = pd.read_csv(os.path.join(data_dir, 'student_placement_data.csv'))
    
    return {
        'xgb': xgb_model,
        'rf': rf_model,
        'voting': voting_model,
        'stacking': stacking_model,
        'salary_reg': salary_reg,
        'cgpa_reg': cgpa_reg,
        'salary_metrics': salary_metrics,
        'scaler': scaler,
        'sem_models': sem_models,
        'sem_scalers': sem_scalers,
        'metadata': metadata,
        'benchmark_df': benchmark_df,
        'progressive_df': progressive_df,
        'feat_imp_df': feat_imp_df,
        'dataset_df': dataset_df
    }

assets = load_assets()

# ----------------- SIDEBAR NAVIGATION -----------------
with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/3135/3135755.png", width=64)
    st.title("EduPredict AI")
    st.caption("Student Performance & Placement Intelligence")
    st.markdown("---")
    
    page = st.radio(
        "Navigation",
        [
            "📝 Predict Student Performance & Placement",
            "📈 What-If Scenario Simulator",
            "👥 Batch & Cohort Placement Dashboard",
            "🔬 ML Benchmarks & Performance Metrics",
            "📚 Research Literature & Fairness Framework"
        ],
        index=0
    )
    
    st.markdown("---")
    st.markdown("### 🛡️ Ethical AI Assurance")
    st.info(
        "Adhering to ethical fairness literature (b2, b4, bi15), non-academic demographic "
        "attributes (*Gender*, *Ethnicity*) are completely omitted to prevent algorithmic bias."
    )
    st.markdown("---")
    st.caption("Production Build v3.2 • Dual-Task ML Engine")

# ----------------- PAGE 1: PREDICT STUDENT PERFORMANCE & PLACEMENT -----------------
if page == "📝 Predict Student Performance & Placement":
    st.markdown('<div class="main-title">🎓 Student Performance & Placement Prediction</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-title">Enter a student’s academic records, behavioral engagement, and technical portfolio to predict their graduating performance, placement tier, and expected CTC package.</div>', unsafe_allow_html=True)

    # Main Input Form
    with st.form("student_prediction_form"):
        st.markdown('<div class="form-section-header">1️⃣ Student Identification</div>', unsafe_allow_html=True)
        col_id1, col_id2, col_id3, col_id4 = st.columns(4)
        with col_id1:
            student_name = st.text_input("Student Full Name", value="Alex Johnson")
        with col_id2:
            student_roll = st.text_input("Roll / Registration No.", value="2024-CS-042")
        with col_id3:
            department = st.selectbox(
                "Department / Branch",
                [
                    "AI & Machine Learning (AIML)",
                    "AI & Data Science (AIDS)",
                    "Cybersecurity",
                    "Robotics & Automation",
                    "Computer Science",
                    "Information Tech",
                    "Electronics & Comm",
                    "Mechanical"
                ]
            )
        with col_id4:
            current_stage = st.selectbox("Current Assessment Semester", ["Sem 3", "Sem 4", "Sem 5", "Sem 6"], index=3)

        st.markdown('<div class="form-section-header">2️⃣ Academic Records & Examination History</div>', unsafe_allow_html=True)
        col_ac1, col_ac2, col_ac3 = st.columns(3)
        with col_ac1:
            tenth_pct = st.number_input("10th Standard (%)", min_value=45.0, max_value=100.0, value=84.5, step=0.5)
            twelfth_pct = st.number_input("12th Standard (%)", min_value=45.0, max_value=100.0, value=82.0, step=0.5)
        with col_ac2:
            sem1_gpa = st.number_input("Semester 1 GPA", min_value=4.0, max_value=10.0, value=7.8, step=0.1)
            sem2_gpa = st.number_input("Semester 2 GPA", min_value=4.0, max_value=10.0, value=8.1, step=0.1)
            sem3_gpa = st.number_input("Semester 3 GPA", min_value=4.0, max_value=10.0, value=8.3, step=0.1)
        with col_ac3:
            sem4_gpa = st.number_input("Semester 4 GPA", min_value=4.0, max_value=10.0, value=8.2 if current_stage in ["Sem 4", "Sem 5", "Sem 6"] else 8.0, step=0.1, disabled=(current_stage == "Sem 3"))
            sem5_gpa = st.number_input("Semester 5 GPA", min_value=4.0, max_value=10.0, value=8.4 if current_stage in ["Sem 5", "Sem 6"] else 8.0, step=0.1, disabled=(current_stage in ["Sem 3", "Sem 4"]))
            sem6_gpa = st.number_input("Semester 6 GPA", min_value=4.0, max_value=10.0, value=8.5 if current_stage == "Sem 6" else 8.0, step=0.1, disabled=(current_stage != "Sem 6"))

        col_bk1, col_bk2 = st.columns(2)
        with col_bk1:
            active_backlogs = st.number_input("Active Standing Backlogs (Arrears)", min_value=0, max_value=8, value=0, help="Standing arrears at time of placement")
        with col_bk2:
            history_backlogs = st.number_input("Total Historical Backlogs", min_value=active_backlogs, max_value=12, value=active_backlogs)

        st.markdown('<div class="form-section-header">3️⃣ Institutional Engagement & Study Habits</div>', unsafe_allow_html=True)
        col_bh1, col_bh2, col_bh3 = st.columns(3)
        with col_bh1:
            attendance = st.slider("Classroom & Lab Attendance (%)", 50.0, 100.0, 87.5, 0.5)
            lms_logins = st.slider("Weekly LMS / Portal Logins", 0, 40, 20)
        with col_bh2:
            submission_rate = st.slider("Assignment Submission Rate (%)", 40.0, 100.0, 95.0, 1.0)
            library_hours = st.slider("Weekly Library / Independent Study Hours", 0, 25, 7)
        with col_bh3:
            extracurricular = st.slider("Extracurricular & Technical Club Activities", 0, 10, 3)

        st.markdown('<div class="form-section-header">4️⃣ Technical Problem Solving, Portfolio & Interview Readiness</div>', unsafe_allow_html=True)
        col_sk1, col_sk2, col_sk3 = st.columns(3)
        with col_sk1:
            coding_score = st.slider("Coding Assessment Score (0–100)", 10.0, 100.0, 78.0, 1.0)
            leetcode_rating = st.number_input("LeetCode / HackerRank Contest Rating", min_value=1000, max_value=2500, value=1720, step=10)
        with col_sk2:
            github_commits = st.number_input("GitHub Public Commits & Contributions", min_value=0, max_value=600, value=160, step=10)
            hackathons_won = st.number_input("Hackathons Won / Top 3 Finishes", min_value=0, max_value=6, value=1)
            internships = st.number_input("Completed Industry Internships", min_value=0, max_value=5, value=1)
        with col_sk3:
            mock_tech = st.slider("Technical Mock Interview Score (0–100)", 20.0, 100.0, 80.0, 1.0)
            mock_hr = st.slider("HR & Behavioral Mock Score (0–100)", 20.0, 100.0, 82.0, 1.0)
            certifications = st.number_input("Recognized Technical Certifications", min_value=0, max_value=6, value=2)

        st.markdown("---")
        submitted = st.form_submit_button("🔮 Predict Student Performance & Placement", use_container_width=True, type="primary")

    # When form is submitted or initial load
    if submitted or 'last_prediction' in st.session_state:
        # Calculate current semester GPAs
        gpas = [sem1_gpa, sem2_gpa, sem3_gpa]
        if current_stage in ["Sem 4", "Sem 5", "Sem 6"]: gpas.append(sem4_gpa)
        if current_stage in ["Sem 5", "Sem 6"]: gpas.append(sem5_gpa)
        if current_stage == "Sem 6": gpas.append(sem6_gpa)
        current_cgpa = round(sum(gpas) / len(gpas), 2)

        comm_score = round((mock_hr / 100.0) * 8.5 + (mock_tech / 100.0) * 1.5, 1)
        soft_skills_rating = round(min(5.0, 2.5 + (mock_hr / 100.0) * 2.5), 1)

        # 1. Performance Prediction (Graduating CGPA Forecast)
        cgpa_features = [tenth_pct, twelfth_pct, sem1_gpa, sem2_gpa, sem3_gpa, attendance, submission_rate, library_hours]
        predicted_final_cgpa = float(assets['cgpa_reg'].predict([cgpa_features])[0])
        # If in Sem 6, actual cumulative is dominant
        if current_stage == "Sem 6":
            predicted_final_cgpa = current_cgpa
        else:
            predicted_final_cgpa = round(0.55 * current_cgpa + 0.45 * predicted_final_cgpa, 2)
            
        # Academic Band
        if predicted_final_cgpa >= 8.5:
            academic_band = "First Class with Distinction ⭐"
            perf_status = "High Performer"
            perf_color = "#15803D"
        elif predicted_final_cgpa >= 7.0:
            academic_band = "First Class Division 🎓"
            perf_status = "Consistent / Solid"
            perf_color = "#1D4ED8"
        elif predicted_final_cgpa >= 6.0:
            academic_band = "Second Class Division 📘"
            perf_status = "Average / Pass"
            perf_color = "#D97706"
        else:
            academic_band = "Academic Warning Zone ⚠️"
            perf_status = "Needs Academic Remediation"
            perf_color = "#DC2626"

        # 2. Placement Prediction
        student_record = {
            'department': department,
            'tenth_percentage': tenth_pct,
            'twelfth_percentage': twelfth_pct,
            'sem1_gpa': sem1_gpa,
            'sem2_gpa': sem2_gpa,
            'sem3_gpa': sem3_gpa,
            'sem4_gpa': sem4_gpa,
            'sem5_gpa': sem5_gpa,
            'sem6_gpa': sem6_gpa,
            'cumulative_cgpa': current_cgpa,
            'current_backlogs': active_backlogs,
            'history_of_backlogs': history_backlogs,
            'attendance_percentage': attendance,
            'lms_logins_weekly': lms_logins,
            'assignment_submission_rate': submission_rate,
            'library_hours_weekly': library_hours,
            'extracurricular_events': extracurricular,
            'coding_score': coding_score,
            'aptitude_score': 74.0,
            'communication_score': comm_score,
            'github_commits': github_commits,
            'leetcode_rating': leetcode_rating,
            'hackathons_won': hackathons_won,
            'mock_interview_tech_score': mock_tech,
            'mock_interview_hr_score': mock_hr,
            'soft_skills_rating': soft_skills_rating,
            'certifications_count': certifications,
            'internships_count': internships
        }

        input_df = pd.DataFrame([student_record])

        # Model Inference
        if current_stage == "Sem 6":
            feat_cols = assets['metadata']['semester_features']['Sem 6']
            scaler = assets['scaler']
            model = assets['voting']
        else:
            feat_cols = assets['metadata']['semester_features'][current_stage]
            scaler = assets['sem_scalers'][current_stage]
            model = assets['sem_models'][current_stage]

        X_scaled = scaler.transform(input_df[feat_cols].values)
        probs = model.predict_proba(X_scaled)[0]
        pred_idx = np.argmax(probs)
        pred_label = assets['metadata']['inv_target_map'][str(pred_idx)]

        # CTC Regressor
        if pred_label != "Not Placed":
            X_reg = assets['scaler'].transform(input_df[assets['metadata']['semester_features']['Sem 6']].values)
            predicted_lpa = max(3.5, float(assets['salary_reg'].predict(X_reg)[0]))
            if pred_label == "Dream / Super Dream":
                predicted_lpa = max(16.0, predicted_lpa)
            elif pred_label == "Core Engineering":
                predicted_lpa = min(15.5, max(7.0, predicted_lpa))
            elif pred_label == "Mass Recruiter":
                predicted_lpa = min(6.5, max(3.5, predicted_lpa))
        else:
            predicted_lpa = 0.0

        is_at_risk = (pred_label == "Not Placed") or (active_backlogs >= 2) or (current_cgpa < 5.8) or (attendance < 75.0)

        # SAVE IN SESSION STATE
        st.session_state['last_prediction'] = {
            'student_name': student_name,
            'student_roll': student_roll,
            'department': department,
            'current_stage': current_stage,
            'predicted_final_cgpa': predicted_final_cgpa,
            'academic_band': academic_band,
            'perf_status': perf_status,
            'pred_label': pred_label,
            'predicted_lpa': predicted_lpa,
            'is_at_risk': is_at_risk,
            'probs': probs,
            'student_record': student_record
        }

        # ----------------- DISPLAY PREDICTION RESULTS -----------------
        st.markdown("---")
        st.markdown(f"### 🎯 Evaluation Results for **{student_name}** (`{student_roll}`) — {department}")

        res1, res2, res3, res4 = st.columns(4)

        with res1:
            st.markdown(f"""
            <div class="result-card">
                <div class="metric-title">📈 Predicted Academic Performance</div>
                <div class="metric-value-lg" style="color:{perf_color};">{predicted_final_cgpa:.2f} <span style="font-size:1.0rem; color:#64748B;">/ 10.0</span></div>
                <div class="metric-sub" style="font-weight:600; color:{perf_color};">{academic_band}</div>
            </div>
            """, unsafe_allow_html=True)

        with res2:
            tier_badge = {
                "Dream / Super Dream": "badge-dream",
                "Core Engineering": "badge-core",
                "Mass Recruiter": "badge-mass",
                "Not Placed": "badge-risk"
            }.get(pred_label, "badge-mass")
            placement_chance = (1.0 - probs[0]) * 100
            st.markdown(f"""
            <div class="result-card">
                <div class="metric-title">💼 Placement Tier Prediction</div>
                <div style="margin: 6px 0;"><span class="{tier_badge}" style="font-size:1.15rem;">{pred_label}</span></div>
                <div class="metric-sub">Placement Probability: <b>{placement_chance:.1f}%</b></div>
            </div>
            """, unsafe_allow_html=True)

        with res3:
            if predicted_lpa > 0:
                lpa_col = "#6D28D9" if predicted_lpa >= 16.0 else "#1D4ED8" if predicted_lpa >= 7.0 else "#D97706"
                lpa_display = f"₹{predicted_lpa:.2f} LPA"
                lpa_sub = "Forecasted Annual CTC"
            else:
                lpa_col = "#DC2626"
                lpa_display = "₹0.00 LPA"
                lpa_sub = "At-Risk / Remediation Needed"

            st.markdown(f"""
            <div class="result-card">
                <div class="metric-title">💰 Forecasted Salary Package</div>
                <div class="metric-value-lg" style="color:{lpa_col};">{lpa_display}</div>
                <div class="metric-sub">{lpa_sub}</div>
            </div>
            """, unsafe_allow_html=True)

        with res4:
            if is_at_risk:
                risk_html = '<span class="badge-risk" style="font-size:1.15rem;">🚨 High Academic Risk</span>'
                risk_sub = "Immediate Intervention Required"
            elif active_backlogs == 1 or current_cgpa < 6.8 or attendance < 80.0:
                risk_html = '<span class="badge-mass" style="font-size:1.15rem;">⚠️ Moderate Attention</span>'
                risk_sub = "Eligible for Mass / Core Roles"
            else:
                risk_html = '<span class="badge-safe" style="font-size:1.15rem;">✅ Safe & Eligible</span>'
                risk_sub = "Meets All Placement Screening Filters"

            st.markdown(f"""
            <div class="result-card">
                <div class="metric-title">🛡️ Institutional Risk Status</div>
                <div style="margin: 6px 0;">{risk_html}</div>
                <div class="metric-sub">{risk_sub}</div>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("---")

        # Visual Analytics Tabs
        tab_insights, tab_plan, tab_radar, tab_report = st.tabs([
            "📊 Probability Breakdown",
            "🛠️ Prescriptive Improvement Roadmap",
            "🕸️ Competency Radar Analysis",
            "📄 Export Official Student Report"
        ])

        with tab_insights:
            c_p1, c_p2 = st.columns([1.3, 1])
            with c_p1:
                tier_names = [assets['metadata']['inv_target_map'][str(i)] for i in range(len(probs))]
                fig_prob = px.bar(
                    x=probs * 100, y=tier_names, orientation='h',
                    color=tier_names,
                    color_discrete_map={
                        "Not Placed": "#EF4444",
                        "Mass Recruiter": "#F59E0B",
                        "Core Engineering": "#3B82F6",
                        "Dream / Super Dream": "#8B5CF6"
                    },
                    labels={'x': 'Likelihood (%)', 'y': 'Placement Tier'},
                    title=f"Placement Tier Likelihood Distribution for {student_name}"
                )
                fig_prob.update_layout(height=280, showlegend=False, margin=dict(l=10, r=10, t=35, b=10))
                st.plotly_chart(fig_prob, width="stretch")

            with c_p2:
                st.markdown("#### Key Predictive Factors")
                contrib_df = explainability.explain_prediction(
                    assets['xgb'], assets['scaler'], input_df, assets['metadata']['semester_features']['Sem 6'], pred_idx
                ).head(6)
                for _, row in contrib_df.iterrows():
                    sign = "🟢 Supports" if row['SHAP_Impact'] > 0 else "🔴 Lowers"
                    st.write(f"• **{row['Feature']}** (`{row['Value']}`): {sign} prediction")

        with tab_plan:
            st.markdown(f"#### Personalized Guidance for {student_name}")
            recs = explainability.generate_recommendations(student_record, pred_label, is_at_risk)
            for r in recs:
                p_class = f"rec-{r['priority'].lower()}" if r['priority'].lower() in ['critical', 'high', 'medium', 'low'] else "rec-low"
                st.markdown(f"""
                <div class="rec-box {p_class}">
                    <div style="font-weight:700; font-size:1.0rem;">[{r['priority']}] {r['category']}: {r['issue']}</div>
                    <div style="margin-top:4px; font-size:0.95rem;">{r['action']}</div>
                </div>
                """, unsafe_allow_html=True)

        with tab_radar:
            st.markdown("#### Competency Profile vs Placement Tier Benchmarks")
            categories = ['Academic (CGPA)', 'DSA & LeetCode', 'Technical Mock', 'HR & Soft Skills', 'Discipline (Attendance)', 'Proof of Work (GitHub)']
            student_scores = [
                min(100, (current_cgpa / 10.0) * 100),
                min(100, (leetcode_rating / 2000.0) * 100),
                mock_tech,
                mock_hr,
                attendance,
                min(100, (github_commits / 200.0) * 80 + hackathons_won * 20)
            ]
            fig_r = go.Figure()
            fig_r.add_trace(go.Scatterpolar(r=student_scores, theta=categories, fill='toself', name=f'{student_name}', line_color='#2563EB'))
            fig_r.add_trace(go.Scatterpolar(r=[72, 70, 70, 75, 82, 55], theta=categories, fill='toself', name='Core Engg Baseline', line_color='#10B981', opacity=0.35))
            fig_r.add_trace(go.Scatterpolar(r=[85, 88, 85, 85, 88, 85], theta=categories, fill='toself', name='Dream Tier Benchmark', line_color='#8B5CF6', opacity=0.3))
            fig_r.update_layout(polar=dict(radialaxis=dict(visible=True, range=[0, 100])), height=420)
            st.plotly_chart(fig_r, width="stretch")

        with tab_report:
            st.markdown("#### Official Student Performance & Placement Evaluation Report")
            report_text = f"""================================================================================
INSTITUTIONAL STUDENT PERFORMANCE & PLACEMENT EVALUATION DOSSIER
EduPredict AI Intelligence Framework
================================================================================

STUDENT PROFILE:
- Name:               {student_name}
- Roll Number:        {student_roll}
- Department:         {department}
- Assessment Stage:   {current_stage}

1. ACADEMIC PERFORMANCE PREDICTION:
- Current Cumulative CGPA:      {current_cgpa:.2f} / 10.0
- Forecasted Final CGPA:        {predicted_final_cgpa:.2f} / 10.0
- Projected Academic Division:  {academic_band}
- Academic Performance Status:  {perf_status}

2. CAREER PLACEMENT & CTC PROJECTION:
- Predicted Placement Tier:     {pred_label}
- Placement Probability:        {placement_chance:.1f}%
- Forecasted Annual CTC:        ₹{predicted_lpa:.2f} LPA
- Early-Warning Risk Flag:      {'HIGH RISK' if is_at_risk else 'SAFE / ELIGIBLE'}

3. COMPETENCY & PORTFOLIO METRICS:
- 10th / 12th Percentage:       {tenth_pct:.1f}% / {twelfth_pct:.1f}%
- Active Backlogs:              {active_backlogs} (History: {history_backlogs})
- Attendance Percentage:        {attendance:.1f}%
- Coding Assessment Score:      {coding_score:.1f} / 100
- LeetCode / Contest Rating:    {leetcode_rating}
- GitHub Public Commits:        {github_commits}
- Technical Mock Interview:     {mock_tech:.1f} / 100
- HR Mock Interview:            {mock_hr:.1f} / 100
- Internships & Certifications: {internships} Internships, {certifications} Certifications

4. PRESCRIPTIVE IMPROVEMENT ROADMAP:
"""
            for i, r in enumerate(recs, 1):
                report_text += f"{i}. [{r['priority']}] {r['category']}\n   Issue: {r['issue']}\n   Action: {r['action']}\n\n"

            report_text += """================================================================================
Generated by EduPredict AI • Grounded in Academic Literature (b2-b13, bi14, bi15)
================================================================================"""
            st.text_area("Report Preview", report_text, height=300)
            st.download_button(
                label=f"📥 Download Evaluation Report for {student_name} (.txt)",
                data=report_text,
                file_name=f"evaluation_report_{student_roll.replace('/', '_')}.txt",
                mime="text/plain"
            )

# ----------------- PAGE 2: WHAT-IF SIMULATOR -----------------
elif page == "📈 What-If Scenario Simulator":
    st.markdown('<div class="main-title">📈 Interactive "What-If" Counterfactual Simulator</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-title">Simulate targeted student interventions: See how specific skill gains, clearing backlogs, and lifting contest ratings transform placement outcomes and CTC.</div>', unsafe_allow_html=True)

    col_base, col_delta = st.columns(2)
    with col_base:
        st.subheader("Current Baseline Profile")
        b_cgpa = st.slider("Baseline CGPA", 5.0, 10.0, 6.7, 0.1, key="b_cgpa")
        b_backlogs = st.number_input("Active Backlogs", 0, 5, 1, key="b_back")
        b_coding = st.slider("Coding Score", 10.0, 100.0, 52.0, 1.0, key="b_code")
        b_leetcode = st.slider("LeetCode Rating", 1100, 2400, 1380, 20, key="b_lc")
        b_mock_tech = st.slider("Tech Mock Score", 20.0, 100.0, 55.0, 1.0, key="b_mt")
        b_attendance = st.slider("Attendance (%)", 50.0, 100.0, 72.0, 1.0, key="b_att")
        b_github = st.slider("GitHub Commits", 0, 500, 45, 10, key="b_gh")

    with col_delta:
        st.subheader("Intervention Levers")
        d_backlogs = st.selectbox("Arrears Clearance", ["Clear All Backlogs to 0", "Keep Active Backlogs"], index=0)
        d_lc_boost = st.slider("Boost LeetCode Rating (+ points)", 0, 600, 320, 20)
        d_mt_boost = st.slider("Improve Tech Mock Score (+ points)", 0, 40, 22, 1)
        d_attendance = st.slider("Lift Attendance to (%)", int(b_attendance), 100, max(85, int(b_attendance)))
        d_gh_boost = st.slider("Increase GitHub Projects / Commits (+)", 0, 250, 120, 10)
        d_cgpa_boost = st.slider("Improve CGPA in remaining terms (+)", 0.0, 2.0, 0.6, 0.1)

    def make_vector(cg, back, code, lc, m_tech, att, gh):
        return {
            'tenth_percentage': 78.0,
            'twelfth_percentage': 75.0,
            'sem1_gpa': cg, 'sem2_gpa': cg, 'sem3_gpa': cg,
            'sem4_gpa': cg, 'sem5_gpa': cg, 'sem6_gpa': cg,
            'cumulative_cgpa': cg,
            'current_backlogs': back,
            'history_of_backlogs': back,
            'attendance_percentage': att,
            'lms_logins_weekly': 16,
            'assignment_submission_rate': 88.0,
            'library_hours_weekly': 5,
            'extracurricular_events': 2,
            'coding_score': code,
            'aptitude_score': 68.0,
            'communication_score': 7.2,
            'github_commits': gh,
            'leetcode_rating': lc,
            'hackathons_won': 1 if lc > 1700 else 0,
            'mock_interview_tech_score': m_tech,
            'mock_interview_hr_score': 75.0,
            'soft_skills_rating': 3.8,
            'certifications_count': 1,
            'internships_count': 1 if lc > 1600 else 0
        }

    base_dict = make_vector(b_cgpa, b_backlogs, b_coding, b_leetcode, b_mock_tech, b_attendance, b_github)
    new_back = 0 if d_backlogs == "Clear All Backlogs to 0" else b_backlogs
    sim_dict = make_vector(
        round(min(10.0, b_cgpa + d_cgpa_boost), 2),
        new_back,
        round(min(100.0, b_coding + (d_lc_boost / 15.0)), 1),
        min(2400, b_leetcode + d_lc_boost),
        min(100.0, b_mock_tech + d_mt_boost),
        d_attendance,
        min(500, b_github + d_gh_boost)
    )

    sem6_cols = assets['metadata']['semester_features']['Sem 6']
    scaler = assets['scaler']
    model = assets['voting']

    X_base = scaler.transform(pd.DataFrame([base_dict])[sem6_cols].values)
    X_sim = scaler.transform(pd.DataFrame([sim_dict])[sem6_cols].values)

    p_base = model.predict_proba(X_base)[0]
    p_sim = model.predict_proba(X_sim)[0]

    pred_base_label = assets['metadata']['inv_target_map'][str(np.argmax(p_base))]
    pred_sim_label = assets['metadata']['inv_target_map'][str(np.argmax(p_sim))]

    lpa_base = 0.0 if pred_base_label == "Not Placed" else float(assets['salary_reg'].predict(X_base)[0])
    lpa_sim = 0.0 if pred_sim_label == "Not Placed" else float(assets['salary_reg'].predict(X_sim)[0])
    if pred_sim_label == "Dream / Super Dream": lpa_sim = max(16.5, lpa_sim)
    elif pred_sim_label == "Core Engineering": lpa_sim = max(7.5, min(15.5, lpa_sim))

    st.markdown("---")
    st.markdown("### 🎯 Simulation Outcome Comparison")
    s_col1, s_col2, s_col3 = st.columns(3)
    with s_col1:
        st.markdown(f'<div class="result-card"><div class="metric-title">Baseline Outcome</div>'
                    f'<div style="font-size:1.3rem; font-weight:700; margin:6px 0;">{pred_base_label}</div>'
                    f'<div style="font-size:1.1rem; color:#64748B;">Est. CTC: ₹{lpa_base:.2f} LPA</div></div>', unsafe_allow_html=True)
    with s_col2:
        st.markdown(f'<div class="result-card" style="border:2px solid #22C55E;"><div class="metric-title">Simulated Outcome (After Fixes)</div>'
                    f'<div style="font-size:1.3rem; font-weight:700; color:#15803D; margin:6px 0;">{pred_sim_label}</div>'
                    f'<div style="font-size:1.1rem; color:#15803D; font-weight:700;">Est. CTC: ₹{lpa_sim:.2f} LPA</div></div>', unsafe_allow_html=True)
    with s_col3:
        lpa_diff = lpa_sim - lpa_base
        diff_text = f"+₹{lpa_diff:.2f} LPA" if lpa_diff > 0 else "₹0.00 LPA"
        st.markdown(f'<div class="result-card"><div class="metric-title">Projected CTC Gain</div>'
                    f'<div class="metric-value-lg" style="color:#2563EB;">{diff_text}</div>'
                    f'<div style="font-size:0.8rem; color:#64748B;">Placement Odds Shift: +{(p_sim[1:].sum() - p_base[1:].sum())*100:.1f}%</div></div>', unsafe_allow_html=True)

    tier_labels = [assets['metadata']['inv_target_map'][str(i)] for i in range(len(p_base))]
    comp_df = pd.DataFrame({
        'Placement Tier': tier_labels * 2,
        'Probability (%)': np.concatenate([p_base * 100, p_sim * 100]),
        'Scenario': ['Before Intervention'] * len(tier_labels) + ['After Intervention'] * len(tier_labels)
    })
    fig_comp = px.bar(
        comp_df, x='Placement Tier', y='Probability (%)', color='Scenario',
        barmode='group',
        color_discrete_sequence=['#94A3B8', '#10B981'],
        title="Tier Probability Shifts Resulting from Profile Interventions"
    )
    fig_comp.update_layout(height=340)
    st.plotly_chart(fig_comp, width="stretch")

# ----------------- PAGE 3: BATCH PLACEMENT DASHBOARD -----------------
elif page == "👥 Batch & Cohort Placement Dashboard":
    st.markdown('<div class="main-title">👥 Institutional Cohort & Placement Dashboard</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-title">Macro-level placement monitoring, department analytics, salary distributions, and filterable at-risk registers.</div>', unsafe_allow_html=True)

    df_all = assets['dataset_df'].copy()
    f_col1, f_col2, f_col3 = st.columns(3)
    with f_col1:
        batches = sorted(df_all['batch_year'].unique(), reverse=True)
        selected_batch = st.selectbox("Graduating Batch Year", ["All Batches"] + list(batches))
    with f_col2:
        depts = ["All Departments"] + sorted(df_all['department'].unique().tolist())
        selected_dept = st.selectbox("Filter Department", depts)
    with f_col3:
        risk_filter = st.selectbox("Filter by Status", ["All Students", "🚨 At-Risk Only", "💼 Placed Only"])

    filtered_df = df_all.copy()
    if selected_batch != "All Batches": filtered_df = filtered_df[filtered_df['batch_year'] == selected_batch]
    if selected_dept != "All Departments": filtered_df = filtered_df[filtered_df['department'] == selected_dept]
    if risk_filter == "🚨 At-Risk Only": filtered_df = filtered_df[filtered_df['at_risk_flag'] == 1]
    elif risk_filter == "💼 Placed Only": filtered_df = filtered_df[filtered_df['placement_category'] != 'Not Placed']

    tot = len(filtered_df)
    placed_count = len(filtered_df[filtered_df['placement_category'] != 'Not Placed'])
    risk_count = len(filtered_df[filtered_df['at_risk_flag'] == 1])
    avg_lpa = filtered_df[filtered_df['package_offered_lpa'] > 0]['package_offered_lpa'].mean()

    kpi1, kpi2, kpi3, kpi4 = st.columns(4)
    with kpi1:
        st.markdown(f'<div class="result-card"><div class="metric-title">Cohort Size</div><div class="metric-value-lg">{tot}</div></div>', unsafe_allow_html=True)
    with kpi2:
        p_pct = (placed_count / tot * 100) if tot > 0 else 0
        st.markdown(f'<div class="result-card"><div class="metric-title">Placement Rate</div><div class="metric-value-lg" style="color:#059669;">{p_pct:.1f}%</div></div>', unsafe_allow_html=True)
    with kpi3:
        r_pct = (risk_count / tot * 100) if tot > 0 else 0
        st.markdown(f'<div class="result-card"><div class="metric-title">At-Risk Rate</div><div class="metric-value-lg" style="color:#DC2626;">{r_pct:.1f}%</div></div>', unsafe_allow_html=True)
    with kpi4:
        st.markdown(f'<div class="result-card"><div class="metric-title">Average Placed CTC</div><div class="metric-value-lg" style="color:#6D28D9;">₹{avg_lpa:.2f} LPA</div></div>', unsafe_allow_html=True)

    st.markdown("---")
    c_c1, c_c2 = st.columns(2)
    with c_c1:
        tier_counts = filtered_df['placement_category'].value_counts().reset_index()
        tier_counts.columns = ['Placement Tier', 'Count']
        fig_pie = px.pie(
            tier_counts, names='Placement Tier', values='Count', hole=0.45,
            color='Placement Tier',
            color_discrete_map={
                "Not Placed": "#EF4444",
                "Mass Recruiter": "#F59E0B",
                "Core Engineering": "#3B82F6",
                "Dream / Super Dream": "#8B5CF6"
            },
            title="Placement Tier Breakdown"
        )
        st.plotly_chart(fig_pie, width="stretch")

    with c_c2:
        placed_df = filtered_df[filtered_df['package_offered_lpa'] > 0]
        fig_box = px.box(
            placed_df, x='department', y='package_offered_lpa',
            color='department',
            title="Salary Package (LPA) by Department"
        )
        fig_box.update_layout(showlegend=False, xaxis_title="", yaxis_title="Package (₹ LPA)")
        st.plotly_chart(fig_box, width="stretch")

    st.markdown("### 📋 Student Roster & Academic Status")
    display_cols = [
        'student_id', 'batch_year', 'department', 'cumulative_cgpa', 'current_backlogs',
        'leetcode_rating', 'github_commits', 'mock_interview_tech_score',
        'placement_category', 'package_offered_lpa', 'at_risk_flag'
    ]
    st.dataframe(filtered_df[display_cols].head(100), width="stretch")

    csv_bytes = filtered_df[display_cols].to_csv(index=False).encode('utf-8')
    st.download_button(
        label="📥 Download Filtered Cohort Risk Report (CSV)",
        data=csv_bytes,
        file_name=f"placement_cohort_report_{selected_batch}.csv",
        mime='text/csv'
    )

# ----------------- PAGE 4: RESEARCH BENCHMARKS -----------------
elif page == "🔬 ML Benchmarks & Performance Metrics":
    st.markdown('<div class="main-title">🔬 Empirical Research & Benchmark Hub</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-title">Multi-algorithm benchmarking on temporal holdout data (Batch 2024), ensemble validation, and progressive trajectory.</div>', unsafe_allow_html=True)

    st.markdown("### 🏆 Algorithm Leaderboard on Unseen Temporal Cohort (Batch 2024)")
    bench_df = assets['benchmark_df'].copy()
    col_t1, col_t2 = st.columns([1.1, 1.4])
    with col_t1:
        st.dataframe(bench_df.style.highlight_max(axis=0, color='#DCFCE7'), width="stretch")
    with col_t2:
        fig_bar = px.bar(
            bench_df, x='Model', y=['Accuracy', 'At_Risk_Recall'],
            barmode='group',
            color_discrete_sequence=['#3B82F6', '#EF4444'],
            title="Accuracy vs At-Risk Recall (%) across Models"
        )
        fig_bar.update_layout(height=340, yaxis_range=[65, 100])
        st.plotly_chart(fig_bar, width="stretch")

    st.markdown("---")
    st.markdown("### 💼 Salary Package Regressor Accuracy")
    s_m = assets['salary_metrics']
    c_reg1, c_reg2, c_reg3 = st.columns(3)
    with c_reg1:
        st.markdown(f'<div class="result-card"><div class="metric-title">Mean Absolute Error (MAE)</div>'
                    f'<div class="metric-value-lg" style="color:#0284C7;">₹{s_m["mae_lpa"]:.2f}L</div></div>', unsafe_allow_html=True)
    with c_reg2:
        st.markdown(f'<div class="result-card"><div class="metric-title">Root Mean Squared Error</div>'
                    f'<div class="metric-value-lg" style="color:#0284C7;">₹{s_m["rmse_lpa"]:.2f}L</div></div>', unsafe_allow_html=True)
    with c_reg3:
        st.markdown(f'<div class="result-card"><div class="metric-title">R² Goodness of Fit</div>'
                    f'<div class="metric-value-lg" style="color:#059669;">{s_m["r2_score"]:.4f}</div></div>', unsafe_allow_html=True)

# ----------------- PAGE 5: LITERATURE & FAIRNESS -----------------
elif page == "📚 Research Literature & Fairness Framework":
    st.markdown('<div class="main-title">📚 Literature Survey & Ethical Guarantees</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-title">Systematic synthesis of 13 academic studies (b2–b13, bi14, bi15) into an actionable and fair ML framework.</div>', unsafe_allow_html=True)

    lit_data = [
        {"#": "b8", "Author (Year)": "Hughes & Dobbins (2015)", "Focus & Method": "Attendance/engagement logs in MOOCs", "Key Result": "Engagement correlates with marks", "Gap Identified": "No predictive model; descriptive only", "How Project Resolves It": "Implements supervised classifiers with formal test metrics"},
        {"#": "b2", "Author (Year)": "Senthil Kumar et al. (2017)", "Focus & Method": "Decision tree for 5 placement categories", "Key Result": "71.66% on 60 real records", "Gap Identified": "Small validation set; no explainability; used gender", "How Project Resolves It": "3,200 multi-batch records; SHAP explanations; gender dropped for fairness"},
        {"#": "b5", "Author (Year)": "Xu et al. (2017)", "Focus & Method": "EWAF ensemble for progressive graduation", "Key Result": "Term-by-term accuracy gain", "Gap Identified": "Ignores skills and placement outcomes", "How Project Resolves It": "Progressive early prediction (Sem 3-6) applied to career placement"},
        {"#": "b3", "Author (Year)": "Rao et al. (2018)", "Focus & Method": "RF, NB, J48 comparison on 5 attributes", "Key Result": "Reported 100% accuracy (flawed)", "Gap Identified": "Severe data leakage (test = train)", "How Project Resolves It": "Honest temporal holdout split (Batches 2021-2023 vs 2024)"},
        {"#": "b4", "Author (Year)": "Taodzera et al. (c. 2018)", "Focus & Method": "DT, SVM, ANN on engineering enrolment", "Key Result": "65.86% Decision Tree accuracy", "Gap Identified": "Only pre-enrolment data; fairness issues (ethnicity)", "How Project Resolves It": "Dynamic multi-semester features; protected demographics omitted"},
        {"#": "b9", "Author (Year)": "Räty et al. (2019)", "Focus & Method": "Survey on perceived employability", "Key Result": "Perception links to ambition/extroversion", "Gap Identified": "Perceptions only; non-predictive", "How Project Resolves It": "Converts soft skills into quantified scoring assessments in ML"},
        {"#": "b6", "Author (Year)": "Musso et al. (2020)", "Focus & Method": "MLP neural network for GPA/retention", "Key Result": "High accuracy; coping drives graduation", "Gap Identified": "Black-box ANN; private college only", "How Project Resolves It": "Interpretable Tree SHAP explanations with actionable recommendations"},
        {"#": "b13", "Author (Year)": "Lonka et al. (2020)", "Focus & Method": "Epistemic profiles and learning conceptions", "Key Result": "3 profiles linked to achievement", "Gap Identified": "Descriptive, Likert-scale self-reports", "How Project Resolves It": "Objective behavioural markers (LMS logins, submission rate)"},
        {"#": "b7", "Author (Year)": "Habets et al. (2020)", "Focus & Method": "21st-century skills to labour market fit", "Key Result": "Skills predict fit (b = 0.88)", "Gap Identified": "Subjective perceptions; no prediction", "How Project Resolves It": "Directly links coding & aptitude metrics to placement tier labels"},
        {"#": "b10", "Author (Year)": "Genkova & Kruse (2020)", "Focus & Method": "Study abroad & cultural intelligence", "Key Result": "Experience builds resilience", "Gap Identified": "Cross-sectional; no placement prediction", "How Project Resolves It": "Includes internships & certifications as quantifiable experience"},
        {"#": "b11", "Author (Year)": "Yang & Li (2020)", "Focus & Method": "Stakeholder data literacy goal model", "Key Result": ">80% consensus on data importance", "Gap Identified": "Conceptual model with no empirical data", "How Project Resolves It": "Provides stakeholder dashboard for students and placement faculty"},
        {"#": "bi14", "Author (Year)": "Alhazmi & Sheneamer (2023)", "Focus & Method": "Admission + Level 1 course grades (RF/XGB)", "Key Result": "66% exact (87% with ±0.5 rounding)", "Gap Identified": "Inflated by rounding; no employability link", "How Project Resolves It": "Exact multi-class scoring without cosmetic rounding tricks"},
        {"#": "bi15", "Author (Year)": "Qin et al. (2023)", "Focus & Method": "SAL&EC neural net with behavioural logs & SMOTE", "Key Result": "94.09% grade early-warning accuracy", "Gap Identified": "Black-box; privacy concerns; predicts marks not placement", "How Project Resolves It": "Applies SMOTE and class-weighting to multi-tier placement & early warning"}
    ]
    st.table(pd.DataFrame(lit_data))
