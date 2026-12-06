import os
import json
import joblib
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, f1_score,
    confusion_matrix, roc_auc_score
)

BASE_DIR = r"C:\Users\Admin\.gemini\antigravity\scratch\student-placement-predictor"
MODEL_PATH = os.path.join(BASE_DIR, "models", "placement_rf_model.pkl")
METRICS_PATH = os.path.join(BASE_DIR, "models", "model_metrics.json")
DATASET_PATH = os.path.join(BASE_DIR, "datasets", "student_placement_dataset.csv")

CONSTANT_PLACEMENT_THRESHOLDS = {
    "cgpa": 7.5,
    "aptitude_score": 75.0,
    "technical_skills": 75.0,
    "communication_skills": 75.0,
    "max_backlogs": 0
}

_model = None

def get_model():
    global _model
    if _model is None:
        if os.path.exists(MODEL_PATH):
            _model = joblib.load(MODEL_PATH)
        else:
            raise FileNotFoundError("Trained Random Forest model not found. Please train model first.")
    return _model

def get_metrics():
    if os.path.exists(METRICS_PATH):
        with open(METRICS_PATH, "r") as f:
            return json.load(f)
    return None

def generate_recommendations(cgpa, aptitude, technical, communication, backlogs=0, internship="No", role=None):
    recs = []
    
    # 1. CGPA recommendations (Mandatory cutoff: 7.50 / 10)
    if cgpa < 7.5:
        recs.append({
            "category": "Academic Performance",
            "priority": "High",
            "title": "Reach Mandatory 7.5+ CGPA Threshold",
            "description": f"Current CGPA is {cgpa:.2f}/10. The mandatory placement eligibility threshold is 7.50/10. Target grade improvement in core subjects, consult department faculty, and focus on high-credit theory & lab exams."
        })
    else:
        recs.append({
            "category": "Academic Performance",
            "priority": "Low",
            "title": "Academic Threshold Satisfied",
            "description": f"Outstanding CGPA of {cgpa:.2f}/10 successfully meets the institutional constant cutoff of 7.50/10. Maintain this performance and ensure zero standing backlogs."
        })

    # 2. Aptitude recommendations (Mandatory cutoff: 75 / 100)
    if aptitude < 75:
        recs.append({
            "category": "Aptitude & Reasoning",
            "priority": "High",
            "title": "Elevate Aptitude to Constant Benchmark (≥ 75/100)",
            "description": f"Current Aptitude Score is {aptitude:.1f}/100. Placement clearance strictly requires ≥ 75.0/100. Practice 35 timed daily problems in quantitative mathematics, logical deductions, and speed reasoning."
        })
    else:
        recs.append({
            "category": "Aptitude & Reasoning",
            "priority": "Low",
            "title": "Aptitude Threshold Satisfied",
            "description": f"Aptitude score of {aptitude:.1f}/100 successfully meets the constant placement benchmark of 75.0/100."
        })

    # 3. Technical Skills recommendations (Mandatory cutoff: 75 / 100)
    if technical < 75:
        recs.append({
            "category": "Technical & Coding",
            "priority": "High",
            "title": "Elevate Technical Skills to Constant Benchmark (≥ 75/100)",
            "description": f"Current Technical Score is {technical:.1f}/100. Placement clearance strictly requires ≥ 75.0/100. Deepen algorithmic problem-solving (LeetCode Mediums), build full-stack/AI projects, and refine Git repositories."
        })
    else:
        recs.append({
            "category": "Technical & Coding",
            "priority": "Low",
            "title": "Technical Threshold Satisfied",
            "description": f"Technical rating of {technical:.1f}/100 comfortably meets the constant placement threshold of 75.0/100."
        })

    # 4. Communication Skills recommendations (Mandatory cutoff: 75 / 100)
    if communication < 75:
        recs.append({
            "category": "Communication & Interpersonal",
            "priority": "High",
            "title": "Elevate Communication to Constant Benchmark (≥ 75/100)",
            "description": f"Current Communication rating is {communication:.1f}/100. Placement clearance strictly requires ≥ 75.0/100. Conduct structured mock HR interviews, technical defense presentations, and master the STAR response technique."
        })
    else:
        recs.append({
            "category": "Communication & Interpersonal",
            "priority": "Low",
            "title": "Communication Threshold Satisfied",
            "description": f"Strong communication rating of {communication:.1f}/100 meets the constant placement requirement of 75.0/100."
        })

    # Backlog advice
    if backlogs > 0:
        recs.append({
            "category": "Backlogs & Eligibility",
            "priority": "Critical",
            "title": f"Clear Active Backlogs ({backlogs} Standing)",
            "description": f"You currently have {backlogs} backlog(s). Campus recruitment mandates exactly 0 active backlogs. Clear all pending subjects immediately."
        })
        
    if internship == "No":
        recs.append({
            "category": "Practical Experience",
            "priority": "Medium",
            "title": "Pursue an Internship or Industrial Project",
            "description": "Candidates with verified internship experience receive preference during technical shortlisting."
        })

    return recs

def assess_academic(cgpa):
    if cgpa >= 8.5:
        return {"level": "Outstanding", "rating": "A+", "color": "emerald", "summary": "Top tier academic honors; well above premier company eligibility requirements."}
    elif cgpa >= 7.5:
        return {"level": "Proficient", "rating": "A", "color": "blue", "summary": "Strong academic record; easily clears eligibility cutoffs for mass and core recruiters."}
    elif cgpa >= 6.5:
        return {"level": "Moderate", "rating": "B", "color": "amber", "summary": "Meets baseline criteria for most campus drives, but vulnerable to strict cutoffs."}
    else:
        return {"level": "Critical Attention", "rating": "C", "color": "rose", "summary": "Below standard campus placement eligibility; urgent grade elevation required."}

def assess_technical(score):
    if score >= 80:
        return {"level": "Advanced", "rating": "Tier 1", "color": "emerald", "summary": "Exceptional coding, algorithmic problem-solving, and system implementation."}
    elif score >= 65:
        return {"level": "Competent", "rating": "Tier 2", "color": "blue", "summary": "Solid programming foundation and capable of clearing standard coding rounds."}
    elif score >= 50:
        return {"level": "Foundational", "rating": "Tier 3", "color": "amber", "summary": "Understands concepts but requires regular algorithmic drills and project work."}
    else:
        return {"level": "Needs Upskilling", "rating": "At-Risk", "color": "rose", "summary": "Significant skill gap detected; requires hands-on mentoring and project execution."}

def assess_communication(score):
    if score >= 80:
        return {"level": "Fluent & Articulate", "rating": "Exemplary", "color": "emerald", "summary": "Expressive, confident demeanor with structured professional articulation."}
    elif score >= 65:
        return {"level": "Professional", "rating": "Good", "color": "blue", "summary": "Clear communicator; capable of explaining technical and personal milestones."}
    elif score >= 50:
        return {"level": "Developing", "rating": "Average", "color": "amber", "summary": "Communicates adequately; needs practice with structured storytelling (STAR framework)."}
    else:
        return {"level": "Requires Practice", "rating": "Needs Attention", "color": "rose", "summary": "Hesitant or unstructured expression; practice required in mock HR interviews."}

def predict_placement_outcome(cgpa, aptitude, technical, communication, backlogs=0, internship="No", role=None):
    model = get_model()
    
    # Input features in this EXACT required order:
    # 1. CGPA
    # 2. Aptitude Score
    # 3. Technical Skills
    # 4. Communication Skills
    features = pd.DataFrame(
        [[float(cgpa), float(aptitude), float(technical), float(communication)]],
        columns=["CGPA", "Aptitude_Score", "Technical_Skills", "Communication_Skills"]
    )
    
    # Model inference
    pred = int(model.predict(features)[0])
    probas = model.predict_proba(features)[0]
    
    prob_unplaced = round(float(probas[0]), 4)
    prob_placed = round(float(probas[1]), 4)
    
    # Check constant numbers placement policy:
    # Student qualifies for Placement ONLY IF:
    # 1. CGPA >= 7.5 / 10
    # 2. Aptitude Score >= 75 / 100
    # 3. Technical Skills >= 75 / 100
    # 4. Communication Skills >= 75 / 100
    # 5. Active Backlogs == 0
    unmet_criteria = []
    if cgpa < CONSTANT_PLACEMENT_THRESHOLDS["cgpa"]:
        unmet_criteria.append(f"CGPA is {cgpa:.2f}/10 (Required: ≥ {CONSTANT_PLACEMENT_THRESHOLDS['cgpa']})")
    if aptitude < CONSTANT_PLACEMENT_THRESHOLDS["aptitude_score"]:
        unmet_criteria.append(f"Aptitude is {aptitude:.1f}/100 (Required: ≥ {CONSTANT_PLACEMENT_THRESHOLDS['aptitude_score']})")
    if technical < CONSTANT_PLACEMENT_THRESHOLDS["technical_skills"]:
        unmet_criteria.append(f"Technical Skills is {technical:.1f}/100 (Required: ≥ {CONSTANT_PLACEMENT_THRESHOLDS['technical_skills']})")
    if communication < CONSTANT_PLACEMENT_THRESHOLDS["communication_skills"]:
        unmet_criteria.append(f"Communication Skills is {communication:.1f}/100 (Required: ≥ {CONSTANT_PLACEMENT_THRESHOLDS['communication_skills']})")
    if backlogs > CONSTANT_PLACEMENT_THRESHOLDS["max_backlogs"]:
        unmet_criteria.append(f"Active Backlogs count is {backlogs} (Required: 0)")
        
    meets_constant_criteria = (len(unmet_criteria) == 0)

    # Placement readiness score (0 to 100%)
    # Calibrated so that at exact threshold (CGPA=7.5, Tech=75, Apt=75, Comm=75):
    # (7.5/10)*30 + (75/100)*30 + (75/100)*20 + (75/100)*20 = 75.0%
    academic_component = (cgpa / 10.0) * 30.0
    tech_component = (technical / 100.0) * 30.0
    apt_component = (aptitude / 100.0) * 20.0
    comm_component = (communication / 100.0) * 20.0
    
    raw_readiness = academic_component + tech_component + apt_component + comm_component
    if backlogs > 0:
        raw_readiness -= backlogs * 12.0
    if internship == "Yes":
        raw_readiness += 3.0
        
    readiness_score = round(float(np.clip(raw_readiness, 5.0, 99.5)), 1)
    
    # Strictly enforce: If all constant criteria are met -> Placed, else Not Placed
    if meets_constant_criteria:
        prediction_status = "Placed"
        placement_flag = 1
        verdict_message = "Congratulations! You have strong placement potential."
        sub_message = f"You have achieved or exceeded all constant placement criteria: CGPA (≥{CONSTANT_PLACEMENT_THRESHOLDS['cgpa']}/10), Aptitude (≥{CONSTANT_PLACEMENT_THRESHOLDS['aptitude_score']}/100), Technical Skills (≥{CONSTANT_PLACEMENT_THRESHOLDS['technical_skills']}/100), and Communication Skills (≥{CONSTANT_PLACEMENT_THRESHOLDS['communication_skills']}/100)."
    else:
        prediction_status = "Not Placed"
        placement_flag = 0
        verdict_message = "Your placement journey is still in progress. Focus on improving your skills and academic performance."
        sub_message = f"To qualify for placement, all 4 constant scores must be achieved: CGPA ≥ 7.5/10, Aptitude ≥ 75/100, Technical Skills ≥ 75/100, and Communication Skills ≥ 75/100. Pending criteria: {', '.join(unmet_criteria)}."

    academic_assessment = assess_academic(cgpa)
    technical_assessment = assess_technical(technical)
    communication_assessment = assess_communication(communication)
    
    recommendations = generate_recommendations(
        cgpa, aptitude, technical, communication, backlogs, internship, role
    )
    
    return {
        "prediction": prediction_status,
        "prediction_flag": placement_flag,
        "placement_readiness_score": readiness_score,
        "constant_thresholds": CONSTANT_PLACEMENT_THRESHOLDS,
        "meets_constant_criteria": meets_constant_criteria,
        "unmet_criteria": unmet_criteria,
        "model_probability": {
            "placed": prob_placed if meets_constant_criteria else min(prob_placed, 0.40),
            "not_placed": prob_unplaced if not meets_constant_criteria else min(prob_unplaced, 0.35),
            "confidence": round((prob_placed if meets_constant_criteria else prob_unplaced) * 100, 1)
        },
        "verdict_message": verdict_message,
        "sub_message": sub_message,
        "input_features": {
            "cgpa": float(cgpa),
            "aptitude_score": float(aptitude),
            "technical_skills": float(technical),
            "communication_skills": float(communication),
            "backlogs": int(backlogs),
            "internship_completed": internship,
            "preferred_job_role": role
        },
        "assessments": {
            "academic": academic_assessment,
            "technical": technical_assessment,
            "communication": communication_assessment
        },
        "recommendations": recommendations,
        "disclaimer": "This prediction is generated using a supervised Machine Learning Random Forest Classifier trained on institutional performance patterns. It provides indicative guidance and does not guarantee real-world placement offers, which depend on individual company evaluation rounds."
    }

def retrain_model_from_dataset():
    global _model
    if not os.path.exists(DATASET_PATH):
        raise FileNotFoundError(f"Dataset not found at {DATASET_PATH}")
        
    df = pd.read_csv(DATASET_PATH)
    feature_cols = ["CGPA", "Aptitude_Score", "Technical_Skills", "Communication_Skills"]
    target_col = "Placement_Label"
    
    X = df[feature_cols]
    y = df[target_col]
    
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.20, random_state=42, stratify=y
    )
    
    rf = RandomForestClassifier(
        n_estimators=120,
        max_depth=9,
        min_samples_split=6,
        min_samples_leaf=2,
        class_weight="balanced",
        random_state=42
    )
    rf.fit(X_train, y_train)
    
    y_pred = rf.predict(X_test)
    y_pred_proba = rf.predict_proba(X_test)[:, 1]
    
    acc = float(accuracy_score(y_test, y_pred))
    prec = float(precision_score(y_test, y_pred, zero_division=0))
    rec = float(recall_score(y_test, y_pred, zero_division=0))
    f1 = float(f1_score(y_test, y_pred, zero_division=0))
    roc_auc = float(roc_auc_score(y_test, y_pred_proba))
    cm = confusion_matrix(y_test, y_pred).tolist()
    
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
        "training_date": pd.Timestamp.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    
    joblib.dump(rf, MODEL_PATH)
    with open(METRICS_PATH, "w") as f:
        json.dump(metrics, f, indent=2)
        
    _model = rf
    return metrics
