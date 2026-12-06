import os
import json
import io
import csv
from flask import Flask, request, jsonify, Response, send_from_directory, send_file
import sqlite3
import pandas as pd

from database.db import get_db_connection, init_db, seed_demo_data
from services.ml_service import (
    predict_placement_outcome,
    get_metrics,
    retrain_model_from_dataset
)
from services.analytics_service import get_dashboard_summary, get_detailed_analytics

BASE_DIR = r"C:\Users\Admin\.gemini\antigravity\scratch\student-placement-predictor"
STATIC_DIR = os.path.join(BASE_DIR, "frontend", "dist")

app = Flask(__name__, static_folder=STATIC_DIR if os.path.exists(STATIC_DIR) else None)

# Enable CORS for all routes natively without external dependency
@app.after_request
def apply_cors(response):
    response.headers["Access-Control-Allow-Origin"] = "*"
    response.headers["Access-Control-Allow-Methods"] = "GET, POST, PUT, DELETE, OPTIONS"
    response.headers["Access-Control-Allow-Headers"] = "Content-Type, Authorization, X-Requested-With"
    return response

@app.route("/<path:dummy>", methods=["OPTIONS"])
@app.route("/", methods=["OPTIONS"])
def options_handler(dummy=None):
    return "", 200

# ----------------- Health & Info -----------------
@app.route("/api/health", methods=["GET"])
def health_check():
    return jsonify({
        "status": "healthy",
        "system": "Student Performance & Placement Prediction System Using Machine Learning",
        "institution": "Shridevi Institute of Engineering and Technology, Tumkur",
        "department": "Artificial Intelligence and Machine Learning",
        "academic_year": "2026–2027",
        "version": "2.4.0",
        "model": "Random Forest Classifier"
    }), 200

# ----------------- Dashboard & Analytics -----------------
@app.route("/api/dashboard", methods=["GET"])
def get_dashboard():
    try:
        data = get_dashboard_summary()
        return jsonify(data), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/api/analytics", methods=["GET"])
def get_analytics():
    try:
        data = get_detailed_analytics()
        return jsonify(data), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# ----------------- Student Management -----------------
@app.route("/api/students", methods=["GET"])
def list_students():
    try:
        search = request.args.get("search", "").strip().lower()
        department = request.args.get("department", "").strip()
        placement = request.args.get("placement", "").strip()
        
        conn = get_db_connection()
        query = "SELECT * FROM students WHERE 1=1"
        params = []
        
        if search:
            query += " AND (LOWER(student_id) LIKE ? OR LOWER(student_name) LIKE ? OR LOWER(preferred_job_role) LIKE ?)"
            s_param = f"%{search}%"
            params.extend([s_param, s_param, s_param])
            
        if department and department != "All":
            query += " AND department = ?"
            params.append(department)
            
        if placement and placement != "All":
            query += " AND predicted_placement = ?"
            params.append(placement)
            
        query += " ORDER BY id DESC"
        
        cursor = conn.cursor()
        cursor.execute(query, params)
        rows = cursor.fetchall()
        
        students = [dict(row) for row in rows]
        conn.close()
        
        return jsonify({
            "total": len(students),
            "students": students
        }), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/api/students/<int:student_id>", methods=["GET"])
def get_student(student_id):
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM students WHERE id = ?", (student_id,))
        row = cursor.fetchone()
        conn.close()
        
        if not row:
            return jsonify({"error": f"Student with ID {student_id} not found."}), 404
            
        return jsonify(dict(row)), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/api/students", methods=["POST"])
def register_student():
    try:
        data = request.get_json() or {}
        
        # Validation
        required_fields = [
            "student_id", "student_name", "age", "gender", "degree",
            "year_of_study", "department", "cgpa", "attendance_percentage",
            "backlogs", "aptitude_score", "communication_skills", "technical_skills",
            "internship_completed", "preferred_job_role", "preferred_industry"
        ]
        
        missing = [f for f in required_fields if f not in data or data[f] is None or str(data[f]).strip() == ""]
        if missing:
            return jsonify({"error": f"Missing required fields: {', '.join(missing)}"}), 400
            
        # Range checks
        cgpa = float(data["cgpa"])
        if not (0.0 <= cgpa <= 10.0):
            return jsonify({"error": "CGPA must be between 0.0 and 10.0"}), 400
            
        attendance = float(data["attendance_percentage"])
        if not (0.0 <= attendance <= 100.0):
            return jsonify({"error": "Attendance percentage must be between 0 and 100"}), 400
            
        aptitude = float(data["aptitude_score"])
        if not (0.0 <= aptitude <= 100.0):
            return jsonify({"error": "Aptitude score must be between 0 and 100"}), 400
            
        communication = float(data["communication_skills"])
        if not (0.0 <= communication <= 100.0):
            return jsonify({"error": "Communication skills must be between 0 and 100"}), 400
            
        technical = float(data["technical_skills"])
        if not (0.0 <= technical <= 100.0):
            return jsonify({"error": "Technical skills must be between 0 and 100"}), 400
            
        backlogs = int(data["backlogs"])
        if backlogs < 0:
            return jsonify({"error": "Number of backlogs cannot be negative"}), 400
            
        valid_departments = ["AI & ML", "AI & DS", "Cyber Security"]
        if data["department"] not in valid_departments:
            return jsonify({"error": f"Invalid department. Must be one of: {', '.join(valid_departments)}"}), 400
            
        # Run ML Placement Prediction
        pred_result = predict_placement_outcome(
            cgpa=cgpa,
            aptitude=aptitude,
            technical=technical,
            communication=communication,
            backlogs=backlogs,
            internship=data["internship_completed"],
            role=data["preferred_job_role"]
        )
        
        conn = get_db_connection()
        cursor = conn.cursor()
        
        # Check uniqueness of student_id
        cursor.execute("SELECT id FROM students WHERE student_id = ?", (data["student_id"],))
        existing = cursor.fetchone()
        if existing:
            conn.close()
            return jsonify({"error": f"Student ID '{data['student_id']}' is already registered."}), 409
            
        cursor.execute("""
        INSERT INTO students (
            student_id, student_name, age, gender, degree, year_of_study, department,
            cgpa, attendance_percentage, backlogs, aptitude_score, communication_skills,
            technical_skills, internship_completed, preferred_job_role, preferred_industry,
            predicted_placement, placement_probability
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            data["student_id"],
            data["student_name"],
            int(data["age"]),
            data["gender"],
            data["degree"],
            data["year_of_study"],
            data["department"],
            cgpa,
            attendance,
            backlogs,
            aptitude,
            communication,
            technical,
            data["internship_completed"],
            data["preferred_job_role"],
            data["preferred_industry"],
            pred_result["prediction"],
            pred_result["model_probability"]["placed"]
        ))
        
        new_id = cursor.lastrowid
        
        # Save to prediction history
        cursor.execute("""
        INSERT INTO predictions_history (
            student_id, student_name, department, cgpa, aptitude_score, technical_skills,
            communication_skills, prediction, readiness_score, probability, recommendations
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            data["student_id"],
            data["student_name"],
            data["department"],
            cgpa,
            aptitude,
            technical,
            communication,
            pred_result["prediction"],
            pred_result["placement_readiness_score"],
            pred_result["model_probability"]["placed"],
            json.dumps(pred_result["recommendations"])
        ))
        
        conn.commit()
        conn.close()
        
        return jsonify({
            "message": "Student successfully registered and evaluated by ML system.",
            "student_id": data["student_id"],
            "db_id": new_id,
            "prediction_details": pred_result
        }), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/api/students/<int:student_id>", methods=["PUT"])
def update_student(student_id):
    try:
        data = request.get_json() or {}
        conn = get_db_connection()
        cursor = conn.cursor()
        
        cursor.execute("SELECT * FROM students WHERE id = ?", (student_id,))
        student = cursor.fetchone()
        if not student:
            conn.close()
            return jsonify({"error": f"Student with ID {student_id} not found."}), 404
            
        cgpa = float(data.get("cgpa", student["cgpa"]))
        attendance = float(data.get("attendance_percentage", student["attendance_percentage"]))
        backlogs = int(data.get("backlogs", student["backlogs"]))
        aptitude = float(data.get("aptitude_score", student["aptitude_score"]))
        technical = float(data.get("technical_skills", student["technical_skills"]))
        communication = float(data.get("communication_skills", student["communication_skills"]))
        internship = data.get("internship_completed", student["internship_completed"])
        role = data.get("preferred_job_role", student["preferred_job_role"])
        
        # Recalculate ML prediction
        pred_result = predict_placement_outcome(
            cgpa=cgpa,
            aptitude=aptitude,
            technical=technical,
            communication=communication,
            backlogs=backlogs,
            internship=internship,
            role=role
        )
        
        cursor.execute("""
        UPDATE students SET
            student_name = ?,
            age = ?,
            gender = ?,
            degree = ?,
            year_of_study = ?,
            department = ?,
            cgpa = ?,
            attendance_percentage = ?,
            backlogs = ?,
            aptitude_score = ?,
            communication_skills = ?,
            technical_skills = ?,
            internship_completed = ?,
            preferred_job_role = ?,
            preferred_industry = ?,
            predicted_placement = ?,
            placement_probability = ?,
            updated_at = CURRENT_TIMESTAMP
        WHERE id = ?
        """, (
            data.get("student_name", student["student_name"]),
            int(data.get("age", student["age"])),
            data.get("gender", student["gender"]),
            data.get("degree", student["degree"]),
            data.get("year_of_study", student["year_of_study"]),
            data.get("department", student["department"]),
            cgpa,
            attendance,
            backlogs,
            aptitude,
            communication,
            technical,
            internship,
            role,
            data.get("preferred_industry", student["preferred_industry"]),
            pred_result["prediction"],
            pred_result["model_probability"]["placed"],
            student_id
        ))
        
        conn.commit()
        conn.close()
        
        return jsonify({
            "message": "Student record updated successfully.",
            "prediction_details": pred_result
        }), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/api/students/<int:student_id>", methods=["DELETE"])
def delete_student(student_id):
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT student_id FROM students WHERE id = ?", (student_id,))
        row = cursor.fetchone()
        if not row:
            conn.close()
            return jsonify({"error": f"Student with ID {student_id} not found."}), 404
            
        cursor.execute("DELETE FROM students WHERE id = ?", (student_id,))
        conn.commit()
        conn.close()
        
        return jsonify({"message": f"Student {row['student_id']} deleted successfully."}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/api/students/export", methods=["GET"])
def export_students_csv():
    try:
        conn = get_db_connection()
        df = pd.read_sql_query("SELECT * FROM students ORDER BY id ASC", conn)
        conn.close()
        
        output = io.StringIO()
        df.to_csv(output, index=False)
        output.seek(0)
        
        return Response(
            output.getvalue(),
            mimetype="text/csv",
            headers={"Content-Disposition": "attachment;filename=students_placement_records.csv"}
        )
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# ----------------- Machine Learning Prediction API -----------------
@app.route("/api/predict", methods=["POST"])
def predict():
    try:
        data = request.get_json() or {}
        
        # Check the 4 mandatory features in order
        # 1. CGPA
        # 2. Aptitude Score
        # 3. Technical Skills
        # 4. Communication Skills
        required_ml_features = ["cgpa", "aptitude_score", "technical_skills", "communication_skills"]
        for f in required_ml_features:
            if f not in data or data[f] is None:
                return jsonify({"error": f"Missing required ML feature: {f}"}), 400
                
        cgpa = float(data["cgpa"])
        aptitude = float(data["aptitude_score"])
        technical = float(data["technical_skills"])
        communication = float(data["communication_skills"])
        
        backlogs = int(data.get("backlogs", 0))
        internship = data.get("internship_completed", "No")
        role = data.get("preferred_job_role", "Machine Learning Engineer")
        student_name = data.get("student_name", "Anonymous Candidate")
        student_id = data.get("student_id", "TEMP-PREDICT")
        department = data.get("department", "AI & ML")
        
        # Validation bounds
        if not (0.0 <= cgpa <= 10.0):
            return jsonify({"error": "CGPA must be between 0.0 and 10.0"}), 400
        if not (0.0 <= aptitude <= 100.0):
            return jsonify({"error": "Aptitude score must be between 0 and 100"}), 400
        if not (0.0 <= technical <= 100.0):
            return jsonify({"error": "Technical skills must be between 0 and 100"}), 400
        if not (0.0 <= communication <= 100.0):
            return jsonify({"error": "Communication skills must be between 0 and 100"}), 400
            
        result = predict_placement_outcome(
            cgpa=cgpa,
            aptitude=aptitude,
            technical=technical,
            communication=communication,
            backlogs=backlogs,
            internship=internship,
            role=role
        )
        
        # Save to predictions_history
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("""
        INSERT INTO predictions_history (
            student_id, student_name, department, cgpa, aptitude_score, technical_skills,
            communication_skills, prediction, readiness_score, probability, recommendations
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            student_id,
            student_name,
            department,
            cgpa,
            aptitude,
            technical,
            communication,
            result["prediction"],
            result["placement_readiness_score"],
            result["model_probability"]["placed"],
            json.dumps(result["recommendations"])
        ))
        conn.commit()
        history_id = cursor.lastrowid
        conn.close()
        
        result["history_id"] = history_id
        return jsonify(result), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/api/predictions/history", methods=["GET"])
def get_prediction_history():
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM predictions_history ORDER BY id DESC LIMIT 50")
        rows = cursor.fetchall()
        conn.close()
        
        history = []
        for r in rows:
            item = dict(r)
            try:
                item["recommendations"] = json.loads(item["recommendations"]) if item["recommendations"] else []
            except:
                item["recommendations"] = []
            history.append(item)
            
        return jsonify({"history": history}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/api/predictions/history", methods=["DELETE"])
def clear_prediction_history():
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM predictions_history")
        conn.commit()
        conn.close()
        return jsonify({"message": "Prediction history cleared successfully."}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# ----------------- Model Performance & Training -----------------
@app.route("/api/model/metrics", methods=["GET"])
def get_model_performance():
    try:
        metrics = get_metrics()
        if not metrics:
            # Retrain if missing
            metrics = retrain_model_from_dataset()
        return jsonify(metrics), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/api/model/retrain", methods=["POST"])
def retrain_model():
    try:
        new_metrics = retrain_model_from_dataset()
        return jsonify({
            "message": "Random Forest model successfully retrained on current dataset.",
            "metrics": new_metrics
        }), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# ----------------- Frontend Static Fallback -----------------
@app.route("/", defaults={"path": ""})
@app.route("/<path:path>")
def serve_frontend(path):
    if path and STATIC_DIR and os.path.isfile(os.path.join(STATIC_DIR, path)):
        return send_from_directory(STATIC_DIR, path)
    if STATIC_DIR and os.path.isfile(os.path.join(STATIC_DIR, "index.html")):
        return send_file(os.path.join(STATIC_DIR, "index.html"))
    return jsonify({
        "status": "online",
        "service": "AI-Powered Student Performance & Placement Prediction Backend",
        "message": "Flask REST API is active. Open the React frontend application to interact."
    }), 200

if __name__ == "__main__":
    init_db()
    seed_demo_data()
    print("Starting Flask API server on http://127.0.0.1:5000 ...")
    app.run(host="127.0.0.1", port=5000, debug=False)
