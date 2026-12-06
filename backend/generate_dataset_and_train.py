import numpy as np
import pandas as pd
import json
import joblib
import os
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, f1_score,
    confusion_matrix, roc_auc_score, classification_report
)

BASE_DIR = r"C:\Users\Admin\.gemini\antigravity\scratch\student-placement-predictor"
DATASET_PATH = os.path.join(BASE_DIR, "datasets", "student_placement_dataset.csv")
MODEL_PATH = os.path.join(BASE_DIR, "models", "placement_rf_model.pkl")
METRICS_PATH = os.path.join(BASE_DIR, "models", "model_metrics.json")

def generate_calibrated_dataset(num_samples=1500, seed=42):
    np.random.seed(seed)
    
    first_names = [
        "Aarav", "Aditi", "Akash", "Ananya", "Arjun", "Bhavya", "Chetan", "Deepa",
        "Divya", "Gautam", "Harini", "Ishaan", "Kavya", "Kiran", "Madhav", "Meera",
        "Naveen", "Neha", "Nikhil", "Pooja", "Pranav", "Priyanka", "Rahul", "Rhea",
        "Rohan", "Sahil", "Sanjay", "Shreya", "Siddharth", "Sneha", "Surya", "Swati",
        "Tanvi", "Varun", "Vidyut", "Vikram", "Yash", "Zoya", "Manish", "Anjali"
    ]
    last_names = [
        "Sharma", "Patel", "Rao", "Nair", "Kulkarni", "Hegde", "Bhat", "Gowda",
        "Shetty", "Reddy", "Verma", "Iyer", "Menon", "Joshi", "Deshmukh", "Pujari",
        "Kumar", "Singh", "Gupta", "Mishra", "Patil", "Chavan", "Naik", "Kamath"
    ]
    
    departments = ["AI & ML", "AI & DS", "Cyber Security"]
    dept_weights = [0.38, 0.35, 0.27]
    
    job_roles = [
        "Machine Learning Engineer", "Data Scientist", "Cybersecurity Analyst",
        "AI Research Associate", "Cloud Solutions Architect", "Full Stack Developer",
        "Data Engineer", "Security Operations Specialist"
    ]
    
    industries = [
        "Product & FinTech", "Enterprise Software", "Healthcare & Biotech",
        "Cybersecurity Services", "Autonomous Systems & Robotics", "Cloud Infrastructure"
    ]
    
    records = []
    
    for i in range(1, num_samples + 1):
        dept = np.random.choice(departments, p=dept_weights)
        gender = np.random.choice(["Male", "Female"], p=[0.58, 0.42])
        name = f"{np.random.choice(first_names)} {np.random.choice(last_names)}"
        student_id = f"SIET-2026-{dept.replace(' ', '').replace('&', '')}-{i:04d}"
        age = int(np.random.choice([21, 22, 23], p=[0.25, 0.65, 0.10]))
        degree = "B.E."
        year = "4th Year"
        
        # Correlated academic & skills generation
        latent_ability = np.random.normal(0, 1)
        
        # CGPA: 4.5 to 9.8
        cgpa = np.clip(7.2 + 0.95 * latent_ability + np.random.normal(0, 0.45), 4.2, 9.9)
        cgpa = round(float(cgpa), 2)
        
        # Attendance: 62% to 98%
        attendance = np.clip(75.0 + 7.5 * latent_ability + np.random.normal(0, 5.0), 60.0, 99.0)
        attendance = round(float(attendance), 1)
        
        # Backlogs (negatively correlated with CGPA and latent ability)
        if cgpa >= 8.0:
            backlogs = int(np.random.choice([0, 1], p=[0.95, 0.05]))
        elif cgpa >= 6.5:
            backlogs = int(np.random.choice([0, 1, 2], p=[0.75, 0.20, 0.05]))
        else:
            backlogs = int(np.random.choice([0, 1, 2, 3, 4], p=[0.35, 0.30, 0.20, 0.10, 0.05]))
            
        # Skill Scores (0-100)
        # 1. Aptitude Score
        aptitude = np.clip(64.0 + 11.5 * latent_ability + np.random.normal(0, 7.5), 25.0, 99.0)
        aptitude = round(float(aptitude), 1)
        
        # 2. Technical Skills
        tech_boost = 3.0 if dept in ["AI & ML", "Cyber Security"] else 0.0
        technical = np.clip(65.0 + 12.0 * latent_ability + tech_boost + np.random.normal(0, 8.0), 22.0, 100.0)
        technical = round(float(technical), 1)
        
        # 3. Communication Skills
        communication = np.clip(64.0 + 9.5 * latent_ability + np.random.normal(0, 8.5), 28.0, 98.0)
        communication = round(float(communication), 1)
        
        # Internship
        internship_prob = 0.82 if (cgpa >= 7.5 and technical >= 70) else (0.50 if cgpa >= 6.5 else 0.20)
        internship = "Yes" if np.random.rand() < internship_prob else "No"
        
        # Job preference
        if dept == "Cyber Security":
            role = np.random.choice(["Cybersecurity Analyst", "Security Operations Specialist", "Cloud Solutions Architect", "Full Stack Developer"])
        elif dept == "AI & DS":
            role = np.random.choice(["Data Scientist", "Data Engineer", "Machine Learning Engineer", "Full Stack Developer"])
        else:
            role = np.random.choice(["Machine Learning Engineer", "AI Research Associate", "Data Scientist", "Full Stack Developer"])
            
        industry = np.random.choice(industries)
        
        # Realistic Placement Ground Truth determination based on Industry Standards:
        # Campus placement criteria at engineering institutions:
        # CGPA >= 6.5 eligibility, aptitude cutoff >= 55-60, tech skills >= 60, communication >= 55.
        # Backlogs severely hinder eligibility.
        
        # Constant placement threshold mandated by user / institutional policy:
        # Student places ONLY IF:
        # CGPA >= 7.5 / 10
        # Aptitude Score >= 75 / 100
        # Technical Skills >= 75 / 100
        # Communication Skills >= 75 / 100
        # Active Backlogs == 0
        if (cgpa >= 7.5 and aptitude >= 75.0 and technical >= 75.0 and communication >= 75.0 and backlogs == 0):
            placed = 1
            placement_status_str = "Placed"
        else:
            placed = 0
            placement_status_str = "Not Placed"
        
        records.append({
            "Student_ID": student_id,
            "Student_Name": name,
            "Age": age,
            "Gender": gender,
            "Degree": degree,
            "Year_of_Study": year,
            "Department": dept,
            "CGPA": cgpa,
            "Attendance_Percentage": attendance,
            "Backlogs": backlogs,
            "Aptitude_Score": aptitude,
            "Technical_Skills": technical,
            "Communication_Skills": communication,
            "Internship_Completed": internship,
            "Preferred_Job_Role": role,
            "Preferred_Industry": industry,
            "Placement_Status": placement_status_str,
            "Placement_Label": placed
        })
        
    df = pd.DataFrame(records)
    return df

def train_and_evaluate_model(df):
    # EXACT 4 input features as explicitly mandated:
    # 1. CGPA
    # 2. Aptitude Score
    # 3. Technical Skills
    # 4. Communication Skills
    feature_cols = ["CGPA", "Aptitude_Score", "Technical_Skills", "Communication_Skills"]
    target_col = "Placement_Label"
    
    X = df[feature_cols]
    y = df[target_col]
    
    # Stratified Train/Test Split (80% train, 20% test)
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.20, random_state=42, stratify=y
    )
    
    # Train Random Forest Classifier
    rf = RandomForestClassifier(
        n_estimators=120,
        max_depth=9,
        min_samples_split=6,
        min_samples_leaf=2,
        class_weight="balanced",
        random_state=42
    )
    
    rf.fit(X_train, y_train)
    
    # Predict on test set
    y_pred = rf.predict(X_test)
    y_pred_proba = rf.predict_proba(X_test)[:, 1]
    
    # Compute genuine metrics
    acc = float(accuracy_score(y_test, y_pred))
    prec = float(precision_score(y_test, y_pred, zero_division=0))
    rec = float(recall_score(y_test, y_pred, zero_division=0))
    f1 = float(f1_score(y_test, y_pred, zero_division=0))
    roc_auc = float(roc_auc_score(y_test, y_pred_proba))
    
    cm = confusion_matrix(y_test, y_pred).tolist()
    # cm format: [[TN, FP], [FN, TP]]
    
    importances = {col: float(imp) for col, imp in zip(feature_cols, rf.feature_importances_)}
    
    metrics = {
        "model_name": "Random Forest Classifier",
        "feature_order": feature_cols,
        "train_samples": len(X_train),
        "test_samples": len(X_test),
        "total_samples": len(df),
        "accuracy": round(acc, 4),
        "precision": round(prec, 4),
        "recall": round(rec, 4),
        "f1_score": round(f1, 4),
        "roc_auc": round(roc_auc, 4),
        "confusion_matrix": {
            "tn": cm[0][0],
            "fp": cm[0][1],
            "fn": cm[1][0],
            "tp": cm[1][1],
            "raw": cm
        },
        "feature_importances": importances,
        "hyperparameters": {
            "n_estimators": 120,
            "max_depth": 9,
            "min_samples_split": 6,
            "min_samples_leaf": 2,
            "random_state": 42
        },
        "training_date": "2026-11-23"
    }
    
    # Save Model and Metrics
    joblib.dump(rf, MODEL_PATH)
    with open(METRICS_PATH, "w") as f:
        json.dump(metrics, f, indent=2)
        
    print(f"=== Real Model Evaluation Results ===")
    print(f"Dataset Size: {len(df)} samples")
    print(f"Accuracy:  {acc * 100:.2f}%")
    print(f"Precision: {prec * 100:.2f}%")
    print(f"Recall:    {rec * 100:.2f}%")
    print(f"F1 Score:  {f1 * 100:.2f}%")
    print(f"ROC AUC:   {roc_auc:.4f}")
    print(f"Confusion Matrix: TN={cm[0][0]}, FP={cm[0][1]}, FN={cm[1][0]}, TP={cm[1][1]}")
    print(f"Feature Importances: {importances}")
    
    return rf, metrics

if __name__ == "__main__":
    print("Generating calibrated student placement dataset...")
    df = generate_calibrated_dataset(num_samples=1500, seed=42)
    df.to_csv(DATASET_PATH, index=False)
    print(f"Dataset saved to: {DATASET_PATH}")
    
    print("\nTraining and evaluating Random Forest Classifier...")
    train_and_evaluate_model(df)
    print("\nModel training and metric serialization complete!")
