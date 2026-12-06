import sqlite3
import os
import json
import pandas as pd

BASE_DIR = r"C:\Users\Admin\.gemini\antigravity\scratch\student-placement-predictor"
DB_PATH = os.path.join(BASE_DIR, "database", "placement_system.db")
DATASET_PATH = os.path.join(BASE_DIR, "datasets", "student_placement_dataset.csv")

def get_db_connection():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Students Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS students (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        student_id TEXT UNIQUE NOT NULL,
        student_name TEXT NOT NULL,
        age INTEGER NOT NULL,
        gender TEXT NOT NULL,
        degree TEXT NOT NULL,
        year_of_study TEXT NOT NULL,
        department TEXT NOT NULL,
        cgpa REAL NOT NULL,
        attendance_percentage REAL NOT NULL,
        backlogs INTEGER NOT NULL,
        aptitude_score REAL NOT NULL,
        communication_skills REAL NOT NULL,
        technical_skills REAL NOT NULL,
        internship_completed TEXT NOT NULL,
        preferred_job_role TEXT NOT NULL,
        preferred_industry TEXT NOT NULL,
        predicted_placement TEXT,
        placement_probability REAL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)
    
    # Prediction History Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS predictions_history (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        student_id TEXT,
        student_name TEXT,
        department TEXT,
        cgpa REAL NOT NULL,
        aptitude_score REAL NOT NULL,
        technical_skills REAL NOT NULL,
        communication_skills REAL NOT NULL,
        prediction TEXT NOT NULL,
        readiness_score REAL NOT NULL,
        probability REAL NOT NULL,
        recommendations TEXT,
        timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)
    
    conn.commit()
    conn.close()

def seed_demo_data(num_records=75, force=False):
    conn = get_db_connection()
    cursor = conn.cursor()
    
    if force:
        cursor.execute("DELETE FROM students")
        cursor.execute("DELETE FROM predictions_history")
        conn.commit()
        
    cursor.execute("SELECT COUNT(*) FROM students")
    count = cursor.fetchone()[0]
    
    if count == 0 and os.path.exists(DATASET_PATH):
        df = pd.read_csv(DATASET_PATH)
        sample_df = df.head(num_records)
        
        for _, row in sample_df.iterrows():
            cursor.execute("""
            INSERT INTO students (
                student_id, student_name, age, gender, degree, year_of_study, department,
                cgpa, attendance_percentage, backlogs, aptitude_score, communication_skills,
                technical_skills, internship_completed, preferred_job_role, preferred_industry,
                predicted_placement, placement_probability
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                row['Student_ID'],
                row['Student_Name'],
                int(row['Age']),
                row['Gender'],
                row['Degree'],
                row['Year_of_Study'],
                row['Department'],
                float(row['CGPA']),
                float(row['Attendance_Percentage']),
                int(row['Backlogs']),
                float(row['Aptitude_Score']),
                float(row['Communication_Skills']),
                float(row['Technical_Skills']),
                row['Internship_Completed'],
                row['Preferred_Job_Role'],
                row['Preferred_Industry'],
                row['Placement_Status'],
                round(float(row['Placement_Label'] * 0.45 + (row['CGPA'] / 10.0) * 0.35 + (row['Technical_Skills'] / 100.0) * 0.20), 2)
            ))
            
            # Also seed some prediction history
            recs = []
            if float(row['CGPA']) < 7.5:
                recs.append("CGPA below constant threshold: Target minimum 7.50+ CGPA in remaining semester exams.")
            if float(row['Aptitude_Score']) < 75.0:
                recs.append("Aptitude below constant threshold: Practice daily quantitative and logical reasoning tests to reach ≥75/100.")
            if float(row['Technical_Skills']) < 75.0:
                recs.append("Technical Skills below constant threshold: Master DSA and build production-grade projects to reach ≥75/100.")
            if float(row['Communication_Skills']) < 75.0:
                recs.append("Communication below constant threshold: Participate in mock HR interviews to reach ≥75/100.")
                
            cursor.execute("""
            INSERT INTO predictions_history (
                student_id, student_name, department, cgpa, aptitude_score, technical_skills,
                communication_skills, prediction, readiness_score, probability, recommendations
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                row['Student_ID'],
                row['Student_Name'],
                row['Department'],
                float(row['CGPA']),
                float(row['Aptitude_Score']),
                float(row['Technical_Skills']),
                float(row['Communication_Skills']),
                row['Placement_Status'],
                round(float((row['CGPA']/10.0)*30 + (row['Technical_Skills']/100.0)*30 + (row['Aptitude_Score']/100.0)*20 + (row['Communication_Skills']/100.0)*20), 1),
                round(float(row['Placement_Label'] * 0.45 + (row['CGPA'] / 10.0) * 0.35 + (row['Technical_Skills'] / 100.0) * 0.20), 2),
                json.dumps(recs)
            ))
            
        conn.commit()
        print(f"Seeded {len(sample_df)} sample student records and prediction history successfully.")
    conn.close()

if __name__ == "__main__":
    init_db()
    seed_demo_data(force=True)
