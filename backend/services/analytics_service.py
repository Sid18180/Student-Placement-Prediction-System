import os
import sqlite3
import pandas as pd
import numpy as np

BASE_DIR = r"C:\Users\Admin\.gemini\antigravity\scratch\student-placement-predictor"
DB_PATH = os.path.join(BASE_DIR, "database", "placement_system.db")
DATASET_PATH = os.path.join(BASE_DIR, "datasets", "student_placement_dataset.csv")

def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def get_dashboard_summary():
    conn = get_db()
    # Read from students table; if empty fallback to dataset
    df = pd.read_sql_query("SELECT * FROM students", conn)
    conn.close()
    
    if df.empty and os.path.exists(DATASET_PATH):
        df = pd.read_csv(DATASET_PATH)
        df.rename(columns={
            "CGPA": "cgpa",
            "Attendance_Percentage": "attendance_percentage",
            "Backlogs": "backlogs",
            "Aptitude_Score": "aptitude_score",
            "Technical_Skills": "technical_skills",
            "Communication_Skills": "communication_skills",
            "Placement_Status": "predicted_placement",
            "Department": "department"
        }, inplace=True)
        
    total_students = len(df)
    if total_students == 0:
        return {
            "total_students": 0,
            "eligible_students": 0,
            "placement_rate": 0,
            "average_cgpa": 0,
            "average_attendance": 0,
            "requiring_improvement": 0,
            "placement_distribution": [],
            "department_placements": [],
            "cgpa_distribution": [],
            "skills_averages": {},
            "trends": [],
            "readiness_overview": []
        }
        
    # KPIs
    # Eligible: CGPA >= 6.5 and backlogs == 0
    eligible_mask = (df["cgpa"] >= 6.5) & (df["backlogs"] == 0)
    eligible_count = int(eligible_mask.sum())
    
    placed_mask = df["predicted_placement"].str.lower() == "placed"
    placed_count = int(placed_mask.sum())
    not_placed_count = total_students - placed_count
    placement_rate = round((placed_count / total_students) * 100, 1)
    
    avg_cgpa = round(float(df["cgpa"].mean()), 2)
    avg_attendance = round(float(df["attendance_percentage"].mean()), 1)
    
    # Requiring improvement: CGPA < 6.5 OR backlogs > 0 OR technical < 55
    improvement_mask = (df["cgpa"] < 6.5) | (df["backlogs"] > 0) | (df["technical_skills"] < 55)
    improvement_count = int(improvement_mask.sum())
    
    # Visualizations
    # 1. Placement vs Non-Placement Pie Chart
    placement_pie = [
        {"name": "Placed", "value": placed_count, "color": "#10b981", "percentage": placement_rate},
        {"name": "Not Placed", "value": not_placed_count, "color": "#f43f5e", "percentage": round(100 - placement_rate, 1)}
    ]
    
    # 2. Department-wise Placement Bar Chart
    dept_placements = []
    for dept, group in df.groupby("department"):
        dept_total = len(group)
        dept_placed = int((group["predicted_placement"].str.lower() == "placed").sum())
        dept_not_placed = dept_total - dept_placed
        dept_rate = round((dept_placed / dept_total) * 100, 1) if dept_total > 0 else 0
        dept_avg_cgpa = round(float(group["cgpa"].mean()), 2)
        dept_placements.append({
            "department": dept,
            "total": dept_total,
            "placed": dept_placed,
            "not_placed": dept_not_placed,
            "placement_rate": dept_rate,
            "avg_cgpa": dept_avg_cgpa
        })
        
    # 3. CGPA Distribution Chart
    cgpa_bins = [
        {"range": "< 6.0", "min": 0, "max": 5.99, "color": "#f43f5e"},
        {"range": "6.0 - 6.9", "min": 6.0, "max": 6.99, "color": "#f59e0b"},
        {"range": "7.0 - 7.9", "min": 7.0, "max": 7.99, "color": "#3b82f6"},
        {"range": "8.0 - 8.9", "min": 8.0, "max": 8.99, "color": "#8b5cf6"},
        {"range": ">= 9.0", "min": 9.0, "max": 10.0, "color": "#10b981"}
    ]
    cgpa_distribution = []
    for b in cgpa_bins:
        b_count = int(((df["cgpa"] >= b["min"]) & (df["cgpa"] <= b["max"])).sum())
        cgpa_distribution.append({
            "range": b["range"],
            "count": b_count,
            "percentage": round((b_count / total_students) * 100, 1),
            "color": b["color"]
        })
        
    # 4. Skills Performance Chart
    skills_performance = [
        {
            "skill": "Technical Skills",
            "overall": round(float(df["technical_skills"].mean()), 1),
            "placed": round(float(df[placed_mask]["technical_skills"].mean()), 1) if placed_count > 0 else 0,
            "not_placed": round(float(df[~placed_mask]["technical_skills"].mean()), 1) if not_placed_count > 0 else 0,
            "benchmark": 75.0
        },
        {
            "skill": "Aptitude Score",
            "overall": round(float(df["aptitude_score"].mean()), 1),
            "placed": round(float(df[placed_mask]["aptitude_score"].mean()), 1) if placed_count > 0 else 0,
            "not_placed": round(float(df[~placed_mask]["aptitude_score"].mean()), 1) if not_placed_count > 0 else 0,
            "benchmark": 75.0
        },
        {
            "skill": "Communication",
            "overall": round(float(df["communication_skills"].mean()), 1),
            "placed": round(float(df[placed_mask]["communication_skills"].mean()), 1) if placed_count > 0 else 0,
            "not_placed": round(float(df[~placed_mask]["communication_skills"].mean()), 1) if not_placed_count > 0 else 0,
            "benchmark": 75.0
        },
        {
            "skill": "Academic Index (x10)",
            "overall": round(float(df["cgpa"].mean() * 10), 1),
            "placed": round(float(df[placed_mask]["cgpa"].mean() * 10), 1) if placed_count > 0 else 0,
            "not_placed": round(float(df[~placed_mask]["cgpa"].mean() * 10), 1) if not_placed_count > 0 else 0,
            "benchmark": 75.0
        }
    ]
    
    # 5. Student Performance Trends (Decile or CGPA bands vs Technical Proficiency)
    trend_buckets = [
        {"band": "CGPA 5.0-6.0", "min": 5.0, "max": 6.0},
        {"band": "CGPA 6.1-7.0", "min": 6.01, "max": 7.0},
        {"band": "CGPA 7.1-8.0", "min": 7.01, "max": 8.0},
        {"band": "CGPA 8.1-9.0", "min": 8.01, "max": 9.0},
        {"band": "CGPA 9.1-10", "min": 9.01, "max": 10.0}
    ]
    trends = []
    for t in trend_buckets:
        sub = df[(df["cgpa"] >= t["min"]) & (df["cgpa"] <= t["max"])]
        if not sub.empty:
            trends.append({
                "band": t["band"],
                "avg_technical": round(float(sub["technical_skills"].mean()), 1),
                "avg_aptitude": round(float(sub["aptitude_score"].mean()), 1),
                "avg_communication": round(float(sub["communication_skills"].mean()), 1),
                "placement_rate": round(float((sub["predicted_placement"].str.lower() == "placed").mean() * 100), 1),
                "count": len(sub)
            })
            
    # 6. Placement Readiness Overview
    # Calculate readiness score for each
    df["readiness"] = (
        (df["cgpa"] / 10.0) * 30.0 +
        (df["technical_skills"] / 100.0) * 30.0 +
        (df["aptitude_score"] / 100.0) * 22.0 +
        (df["communication_skills"] / 100.0) * 18.0 -
        df["backlogs"] * 8.0
    ).clip(5.0, 100.0)
    
    readiness_buckets = [
        {"category": "High Placement Potential (>= 75%)", "min": 75.0, "max": 100.0, "status": "Ready", "color": "#10b981"},
        {"category": "Moderate Placement Potential (60-74%)", "min": 60.0, "max": 74.99, "status": "Progressing", "color": "#3b82f6"},
        {"category": "Needs Moderate Support (45-59%)", "min": 45.0, "max": 59.99, "status": "Developing", "color": "#f59e0b"},
        {"category": "Critical Intervention Needed (< 45%)", "min": 0.0, "max": 44.99, "status": "At Risk", "color": "#f43f5e"}
    ]
    readiness_overview = []
    for r in readiness_buckets:
        r_count = int(((df["readiness"] >= r["min"]) & (df["readiness"] <= r["max"])).sum())
        readiness_overview.append({
            "category": r["category"],
            "count": r_count,
            "percentage": round((r_count / total_students) * 100, 1),
            "status": r["status"],
            "color": r["color"]
        })

    return {
        "total_students": total_students,
        "eligible_students": eligible_count,
        "placement_rate": placement_rate,
        "average_cgpa": avg_cgpa,
        "average_attendance": avg_attendance,
        "requiring_improvement": improvement_count,
        "placement_pie": placement_pie,
        "department_placements": dept_placements,
        "cgpa_distribution": cgpa_distribution,
        "skills_performance": skills_performance,
        "trends": trends,
        "readiness_overview": readiness_overview,
        "is_demo_data": True
    }

def get_detailed_analytics():
    conn = get_db()
    df = pd.read_sql_query("SELECT * FROM students", conn)
    conn.close()
    
    if df.empty and os.path.exists(DATASET_PATH):
        df = pd.read_csv(DATASET_PATH)
        df.rename(columns={
            "CGPA": "cgpa",
            "Attendance_Percentage": "attendance_percentage",
            "Backlogs": "backlogs",
            "Aptitude_Score": "aptitude_score",
            "Technical_Skills": "technical_skills",
            "Communication_Skills": "communication_skills",
            "Placement_Status": "predicted_placement",
            "Department": "department",
            "Gender": "gender",
            "Internship_Completed": "internship_completed",
            "Preferred_Job_Role": "preferred_job_role",
            "Preferred_Industry": "preferred_industry"
        }, inplace=True)
        
    # Department breakdown with deep metrics
    dept_analytics = []
    for dept, g in df.groupby("department"):
        total = len(g)
        placed = int((g["predicted_placement"].str.lower() == "placed").sum())
        internship_count = int((g["internship_completed"].str.lower() == "yes").sum())
        dept_analytics.append({
            "department": dept,
            "total_students": total,
            "placed_count": placed,
            "unplaced_count": total - placed,
            "placement_rate": round((placed / total) * 100, 1) if total > 0 else 0,
            "avg_cgpa": round(float(g["cgpa"].mean()), 2),
            "avg_attendance": round(float(g["attendance_percentage"].mean()), 1),
            "avg_aptitude": round(float(g["aptitude_score"].mean()), 1),
            "avg_technical": round(float(g["technical_skills"].mean()), 1),
            "avg_communication": round(float(g["communication_skills"].mean()), 1),
            "internship_rate": round((internship_count / total) * 100, 1) if total > 0 else 0,
            "zero_backlogs_rate": round(float((g["backlogs"] == 0).mean() * 100), 1)
        })
        
    # Skills Gap Analysis (Constant Placement Benchmark vs Department Averages)
    benchmarks = {"aptitude": 75.0, "technical": 75.0, "communication": 75.0, "cgpa_index": 75.0}
    skills_gap = []
    for dept, g in df.groupby("department"):
        avg_tech = round(float(g["technical_skills"].mean()), 1)
        avg_apt = round(float(g["aptitude_score"].mean()), 1)
        avg_comm = round(float(g["communication_skills"].mean()), 1)
        avg_cgpa_idx = round(float(g["cgpa"].mean() * 10), 1)
        
        skills_gap.append({
            "department": dept,
            "technical_gap": round(avg_tech - benchmarks["technical"], 1),
            "aptitude_gap": round(avg_apt - benchmarks["aptitude"], 1),
            "communication_gap": round(avg_comm - benchmarks["communication"], 1),
            "academic_gap": round(avg_cgpa_idx - benchmarks["cgpa_index"], 1),
            "technical_current": avg_tech,
            "aptitude_current": avg_apt,
            "communication_current": avg_comm,
            "academic_current": avg_cgpa_idx
        })
        
    # Role preferences distribution
    role_dist = []
    for role, g in df.groupby("preferred_job_role"):
        role_dist.append({
            "role": role,
            "count": len(g),
            "placed": int((g["predicted_placement"].str.lower() == "placed").sum()),
            "placement_rate": round(float((g["predicted_placement"].str.lower() == "placed").mean() * 100), 1)
        })
    role_dist.sort(key=lambda x: x["count"], reverse=True)
    
    # Gender placement equality metrics
    gender_metrics = []
    for gen, g in df.groupby("gender"):
        g_total = len(g)
        g_placed = int((g["predicted_placement"].str.lower() == "placed").sum())
        gender_metrics.append({
            "gender": gen,
            "total": g_total,
            "placed": g_placed,
            "rate": round((g_placed / g_total) * 100, 1) if g_total > 0 else 0,
            "avg_cgpa": round(float(g["cgpa"].mean()), 2),
            "avg_tech": round(float(g["technical_skills"].mean()), 1)
        })

    return {
        "department_analytics": dept_analytics,
        "skills_gap": skills_gap,
        "benchmarks": benchmarks,
        "role_distribution": role_dist,
        "gender_metrics": gender_metrics
    }
