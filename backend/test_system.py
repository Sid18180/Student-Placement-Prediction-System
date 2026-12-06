import sys
import os
import json

BASE_DIR = r"C:\Users\Admin\.gemini\antigravity\scratch\student-placement-predictor"
sys.path.insert(0, os.path.join(BASE_DIR, "backend"))

from app import app
from database.db import init_db, seed_demo_data

def run_all_tests():
    print("==================================================")
    print("RUNNING END-TO-END PLACEMENT PREDICTION TESTS")
    print("==================================================")
    
    init_db()
    seed_demo_data()
    client = app.test_client()
    
    # 1. Test Health Endpoint
    res = client.get("/api/health")
    assert res.status_code == 200, f"Health check failed: {res.status_code}"
    health_data = res.get_json()
    print("[PASS] /api/health:", health_data["system"])
    assert health_data["institution"] == "Shridevi Institute of Engineering and Technology, Tumkur"
    assert health_data["academic_year"] == "2026–2027"

    # 2. Test Dashboard Endpoint
    res = client.get("/api/dashboard")
    assert res.status_code == 200, f"Dashboard failed: {res.status_code}"
    dash_data = res.get_json()
    print(f"[PASS] /api/dashboard: Total Students={dash_data['total_students']}, Eligible={dash_data['eligible_students']}, Rate={dash_data['placement_rate']}%")
    assert "placement_pie" in dash_data
    assert "department_placements" in dash_data
    assert "cgpa_distribution" in dash_data
    assert "skills_performance" in dash_data
    assert "trends" in dash_data
    assert "readiness_overview" in dash_data

    # 3. Test Model Metrics Endpoint (actual evaluation results)
    res = client.get("/api/model/metrics")
    assert res.status_code == 200, f"Model metrics failed: {res.status_code}"
    metrics_data = res.get_json()
    print(f"[PASS] /api/model/metrics: Accuracy={metrics_data['accuracy']*100:.2f}%, F1={metrics_data['f1_score']*100:.2f}%, AUC={metrics_data['roc_auc']}")
    assert metrics_data["model_name"] == "Random Forest Classifier"
    assert metrics_data["feature_order"] == ["CGPA", "Aptitude_Score", "Technical_Skills", "Communication_Skills"]
    assert "confusion_matrix" in metrics_data
    assert "feature_importances" in metrics_data

    # 4. Test Prediction Endpoint - Exact Constant Numbers Threshold (CGPA 7.5, Aptitude 75, Tech 75, Comm 75)
    exact_input = {
        "cgpa": 7.50,
        "aptitude_score": 75.0,
        "technical_skills": 75.0,
        "communication_skills": 75.0,
        "student_name": "Aditi Rao",
        "student_id": "SIET-TEST-EXACT",
        "department": "AI & ML",
        "backlogs": 0,
        "internship_completed": "No",
        "preferred_job_role": "Machine Learning Engineer"
    }
    res = client.post("/api/predict", data=json.dumps(exact_input), content_type="application/json")
    assert res.status_code == 200, f"Predict failed: {res.status_code}"
    pred_exact = res.get_json()
    print(f"[PASS] /api/predict (Exact Constant Threshold 7.5 & 75s): Verdict='{pred_exact['prediction']}', Readiness={pred_exact['placement_readiness_score']}%, MetAll={pred_exact['meets_constant_criteria']}")
    assert pred_exact["prediction"] == "Placed"
    assert pred_exact["placement_readiness_score"] == 75.0
    assert pred_exact["verdict_message"] == "Congratulations! You have strong placement potential."

    # 4b. Test Prediction Endpoint - High Scorer Candidate
    high_input = {
        "cgpa": 8.75,
        "aptitude_score": 85.0,
        "technical_skills": 88.0,
        "communication_skills": 82.0,
        "student_name": "Arjun Rao",
        "student_id": "SIET-TEST-001",
        "department": "AI & ML",
        "backlogs": 0,
        "internship_completed": "Yes",
        "preferred_job_role": "Machine Learning Engineer"
    }
    res = client.post("/api/predict", data=json.dumps(high_input), content_type="application/json")
    assert res.status_code == 200, f"Predict failed: {res.status_code}"
    pred_data = res.get_json()
    print(f"[PASS] /api/predict (High): Verdict='{pred_data['prediction']}', Readiness={pred_data['placement_readiness_score']}%, Msg='{pred_data['verdict_message']}'")
    assert pred_data["prediction"] == "Placed"
    assert pred_data["verdict_message"] == "Congratulations! You have strong placement potential."
    assert len(pred_data["recommendations"]) > 0

    # 4c. Test Prediction Endpoint - One Metric Below Threshold (CGPA 7.4 < 7.5)
    borderline_input = {
        "cgpa": 7.40,
        "aptitude_score": 75.0,
        "technical_skills": 75.0,
        "communication_skills": 75.0,
        "student_name": "Borderline Candidate",
        "student_id": "SIET-TEST-BORDER",
        "department": "AI & DS",
        "backlogs": 0,
        "internship_completed": "No",
        "preferred_job_role": "Data Scientist"
    }
    res = client.post("/api/predict", data=json.dumps(borderline_input), content_type="application/json")
    assert res.status_code == 200
    pred_border = res.get_json()
    print(f"[PASS] /api/predict (Borderline CGPA 7.4 < 7.5): Verdict='{pred_border['prediction']}', MetAll={pred_border['meets_constant_criteria']}")
    assert pred_border["prediction"] == "Not Placed"
    assert pred_border["verdict_message"] == "Your placement journey is still in progress. Focus on improving your skills and academic performance."
    assert len(pred_border["unmet_criteria"]) > 0

    # 5. Test Prediction Endpoint - At Risk Candidate
    low_input = {
        "cgpa": 5.80,
        "aptitude_score": 42.0,
        "technical_skills": 45.0,
        "communication_skills": 50.0,
        "student_name": "Kiran Kumar",
        "student_id": "SIET-TEST-002",
        "department": "Cyber Security",
        "backlogs": 2,
        "internship_completed": "No",
        "preferred_job_role": "Cybersecurity Analyst"
    }
    res = client.post("/api/predict", data=json.dumps(low_input), content_type="application/json")
    assert res.status_code == 200, f"Predict low failed: {res.status_code}"
    pred_low = res.get_json()
    print(f"[PASS] /api/predict (Low): Verdict='{pred_low['prediction']}', Readiness={pred_low['placement_readiness_score']}%, Msg='{pred_low['verdict_message']}'")
    assert pred_low["prediction"] == "Not Placed"
    assert pred_low["verdict_message"] == "Your placement journey is still in progress. Focus on improving your skills and academic performance."
    assert "disclaimer" in pred_low

    # 6. Test Student Registration (POST /api/students)
    new_student = {
        "student_id": "SIET-2026-AIML-9999",
        "student_name": "Tanvi Bhat",
        "age": 22,
        "gender": "Female",
        "degree": "B.E.",
        "year_of_study": "4th Year",
        "department": "AI & ML",
        "cgpa": 8.4,
        "attendance_percentage": 88.5,
        "backlogs": 0,
        "aptitude_score": 78.0,
        "technical_skills": 84.0,
        "communication_skills": 80.0,
        "internship_completed": "Yes",
        "preferred_job_role": "Data Scientist",
        "preferred_industry": "Product & FinTech"
    }
    res = client.post("/api/students", data=json.dumps(new_student), content_type="application/json")
    assert res.status_code in [201, 409], f"Student registration failed: {res.status_code}"
    print(f"[PASS] /api/students (POST): Successfully handled registration for {new_student['student_name']}")

    # 7. Test Student Listing, Search & Filters
    res = client.get("/api/students?department=AI%20%26%20ML&placement=Placed")
    assert res.status_code == 200
    stu_list = res.get_json()
    print(f"[PASS] /api/students (GET filter): Found {stu_list['total']} placed AI & ML students")

    # 8. Test Analytics Endpoint
    res = client.get("/api/analytics")
    assert res.status_code == 200
    ana_data = res.get_json()
    print(f"[PASS] /api/analytics: Evaluated {len(ana_data['department_analytics'])} departments, {len(ana_data['skills_gap'])} skill gaps")

    # 9. Test CSV Export
    res = client.get("/api/students/export")
    assert res.status_code == 200
    assert "text/csv" in res.content_type
    print("[PASS] /api/students/export: CSV file generated successfully")

    # 10. Test Static Frontend Route
    res = client.get("/")
    assert res.status_code == 200
    print("[PASS] GET /: React frontend served successfully")

    print("==================================================")
    print("ALL 10 VERIFICATION TESTS PASSED SUCCESSFULLY! ")
    print("==================================================")

if __name__ == "__main__":
    run_all_tests()
