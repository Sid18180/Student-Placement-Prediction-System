"""
Enhanced Model Training & Validation Pipeline
Implements:
1. Feature set with Technical Portfolio & Mock Interview Metrics
2. Hyperparameter Optimization via RandomizedSearchCV
3. Ensemble Architecture: Tuned XGBoost, Random Forest, Soft Voting & Stacking Classifiers
4. Dual Prediction: Placement Classification + Salary Package (LPA) Regression
5. Progressive Multi-Semester Trajectory (Sem 3 to Sem 6)
6. Imbalance Mitigation via SMOTE
7. Temporal Holdout Validation (Train: 2021-2023, Test: 2024)
"""

import os
import json
import joblib
import numpy as np
import pandas as pd
from sklearn.model_selection import StratifiedKFold, RandomizedSearchCV
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import (
    RandomForestClassifier,
    VotingClassifier,
    StackingClassifier,
    RandomForestRegressor,
    GradientBoostingRegressor,
    VotingRegressor
)
from sklearn.tree import DecisionTreeClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.svm import SVC
from sklearn.neural_network import MLPClassifier
from xgboost import XGBClassifier, XGBRegressor
from imblearn.over_sampling import SMOTE
from sklearn.metrics import (
    accuracy_score, f1_score, precision_score, recall_score,
    mean_absolute_error, mean_squared_error, r2_score
)

SEMESTER_FEATURES = {
    'Sem 3': [
        'tenth_percentage', 'twelfth_percentage', 'sem1_gpa', 'sem2_gpa', 'sem3_gpa',
        'current_backlogs', 'attendance_percentage', 'lms_logins_weekly',
        'assignment_submission_rate', 'library_hours_weekly', 'extracurricular_events',
        'coding_score', 'aptitude_score', 'communication_score',
        'github_commits', 'leetcode_rating', 'soft_skills_rating',
        'certifications_count', 'internships_count'
    ],
    'Sem 4': [
        'tenth_percentage', 'twelfth_percentage', 'sem1_gpa', 'sem2_gpa', 'sem3_gpa', 'sem4_gpa',
        'current_backlogs', 'attendance_percentage', 'lms_logins_weekly',
        'assignment_submission_rate', 'library_hours_weekly', 'extracurricular_events',
        'coding_score', 'aptitude_score', 'communication_score',
        'github_commits', 'leetcode_rating', 'soft_skills_rating',
        'certifications_count', 'internships_count'
    ],
    'Sem 5': [
        'tenth_percentage', 'twelfth_percentage', 'sem1_gpa', 'sem2_gpa', 'sem3_gpa', 'sem4_gpa', 'sem5_gpa',
        'current_backlogs', 'attendance_percentage', 'lms_logins_weekly',
        'assignment_submission_rate', 'library_hours_weekly', 'extracurricular_events',
        'coding_score', 'aptitude_score', 'communication_score',
        'github_commits', 'leetcode_rating', 'hackathons_won',
        'mock_interview_tech_score', 'mock_interview_hr_score', 'soft_skills_rating',
        'certifications_count', 'internships_count'
    ],
    'Sem 6': [
        'tenth_percentage', 'twelfth_percentage', 'sem1_gpa', 'sem2_gpa', 'sem3_gpa', 'sem4_gpa', 'sem5_gpa', 'sem6_gpa',
        'cumulative_cgpa', 'current_backlogs', 'history_of_backlogs',
        'attendance_percentage', 'lms_logins_weekly',
        'assignment_submission_rate', 'library_hours_weekly', 'extracurricular_events',
        'coding_score', 'aptitude_score', 'communication_score',
        'github_commits', 'leetcode_rating', 'hackathons_won',
        'mock_interview_tech_score', 'mock_interview_hr_score', 'soft_skills_rating',
        'certifications_count', 'internships_count'
    ]
}

TARGET_MAP = {
    "Not Placed": 0,
    "Mass Recruiter": 1,
    "Core Engineering": 2,
    "Dream / Super Dream": 3
}
INV_TARGET_MAP = {v: k for k, v in TARGET_MAP.items()}

def tune_xgboost(X_train, y_train):
    print("\n🔍 Hyperparameter Tuning: XGBoost...")
    param_dist = {
        'n_estimators': [100, 150, 200],
        'max_depth': [3, 5, 7],
        'learning_rate': [0.03, 0.07, 0.12],
        'subsample': [0.8, 1.0],
        'colsample_bytree': [0.8, 1.0]
    }
    xgb_base = XGBClassifier(eval_metric='mlogloss', random_state=42)
    search = RandomizedSearchCV(
        xgb_base, param_distributions=param_dist,
        n_iter=8, cv=3, scoring='f1_macro', n_jobs=-1, random_state=42
    )
    search.fit(X_train, y_train)
    print(f"  Best XGB Params: {search.best_params_}")
    return search.best_estimator_

def tune_random_forest(X_train, y_train):
    print("\n🔍 Hyperparameter Tuning: Random Forest...")
    param_dist = {
        'n_estimators': [100, 150, 200],
        'max_depth': [8, 12, 16],
        'min_samples_split': [2, 5],
        'min_samples_leaf': [1, 2]
    }
    rf_base = RandomForestClassifier(random_state=42, class_weight='balanced')
    search = RandomizedSearchCV(
        rf_base, param_distributions=param_dist,
        n_iter=6, cv=3, scoring='f1_macro', n_jobs=-1, random_state=42
    )
    search.fit(X_train, y_train)
    print(f"  Best RF Params: {search.best_params_}")
    return search.best_estimator_

def train_and_evaluate():
    base_dir = os.path.dirname(__file__)
    data_path = os.path.join(base_dir, 'data', 'student_placement_data.csv')
    models_dir = os.path.join(base_dir, 'models')
    os.makedirs(models_dir, exist_ok=True)
    
    df = pd.read_csv(data_path)
    df['target'] = df['placement_category'].map(TARGET_MAP)
    
    # Temporal Split: Batches 2021-2023 for Train, 2024 for Test
    train_mask = df['batch_year'] < 2024
    test_mask = df['batch_year'] == 2024
    
    df_train = df[train_mask].copy()
    df_test = df[test_mask].copy()
    
    print(f"Dataset split: Train (Batches 2021-2023) = {len(df_train)} | Test (Batch 2024) = {len(df_test)}")
    
    # ---------------- 1. CLASSIFICATION PIPELINE (Sem 6) ----------------
    sem6_features = SEMESTER_FEATURES['Sem 6']
    X_train_raw = df_train[sem6_features].values
    y_train = df_train['target'].values
    X_test_raw = df_test[sem6_features].values
    y_test = df_test['target'].values
    
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train_raw)
    X_test_scaled = scaler.transform(X_test_raw)
    
    # SMOTE for class imbalance
    smote = SMOTE(random_state=42)
    X_train_smote, y_train_smote = smote.fit_resample(X_train_scaled, y_train)
    
    # Perform Hyperparameter Tuning on XGBoost and Random Forest
    tuned_xgb = tune_xgboost(X_train_smote, y_train_smote)
    tuned_rf = tune_random_forest(X_train_smote, y_train_smote)
    
    # Baseline & Advanced Models
    dt_model = DecisionTreeClassifier(max_depth=7, random_state=42, class_weight='balanced')
    lr_model = LogisticRegression(max_iter=1000, random_state=42, class_weight='balanced')
    svm_model = SVC(kernel='rbf', C=2.0, probability=True, random_state=42, class_weight='balanced')
    mlp_model = MLPClassifier(hidden_layer_sizes=(64, 32), max_iter=500, random_state=42, early_stopping=True)
    
    # Advanced Ensembles
    print("\n🏗️ Building Voting & Stacking Ensembles...")
    voting_ensemble = VotingClassifier(
        estimators=[
            ('xgb', tuned_xgb),
            ('rf', tuned_rf),
            ('mlp', mlp_model)
        ],
        voting='soft'
    )
    
    stacking_ensemble = StackingClassifier(
        estimators=[
            ('xgb', tuned_xgb),
            ('rf', tuned_rf),
            ('mlp', mlp_model)
        ],
        final_estimator=LogisticRegression(max_iter=500, random_state=42),
        cv=3
    )
    
    models = {
        'Voting Ensemble (XGB+RF+MLP)': voting_ensemble,
        'Stacking Ensemble': stacking_ensemble,
        'XGBoost (Tuned)': tuned_xgb,
        'Random Forest (Tuned)': tuned_rf,
        'MLP (ANN)': mlp_model,
        'SVM (RBF Kernel)': svm_model,
        'Logistic Regression': lr_model,
        'Decision Tree': dt_model
    }
    
    benchmark_results = []
    print("\n--- Model Benchmark on Temporal Holdout (Batch 2024) ---")
    fitted_models = {}
    
    for name, model in models.items():
        model.fit(X_train_smote, y_train_smote)
        preds = model.predict(X_test_scaled)
        
        acc = accuracy_score(y_test, preds)
        macro_f1 = f1_score(y_test, preds, average='macro')
        weighted_f1 = f1_score(y_test, preds, average='weighted')
        at_risk_recall = recall_score(y_test == 0, preds == 0)
        
        benchmark_results.append({
            'Model': name,
            'Accuracy': round(acc * 100, 2),
            'Macro_F1': round(macro_f1, 4),
            'Weighted_F1': round(weighted_f1, 4),
            'At_Risk_Recall': round(at_risk_recall * 100, 2)
        })
        fitted_models[name] = model
        print(f"[{name}] Acc: {acc*100:.2f}% | Macro-F1: {macro_f1:.4f} | At-Risk Recall: {at_risk_recall*100:.2f}%")
        
    benchmark_df = pd.DataFrame(benchmark_results).sort_values(by='Macro_F1', ascending=False)
    benchmark_df.to_csv(os.path.join(models_dir, 'benchmark_metrics.csv'), index=False)
    
    # ---------------- 2. SALARY REGRESSION PIPELINE ----------------
    print("\n💼 Training Salary Package (LPA) Regression Engine...")
    # Train on placed students to predict realistic CTC
    train_placed = df_train[df_train['package_offered_lpa'] > 0]
    test_placed = df_test[df_test['package_offered_lpa'] > 0]
    
    X_train_reg = scaler.transform(train_placed[sem6_features].values)
    y_train_reg = train_placed['package_offered_lpa'].values
    X_test_reg = scaler.transform(test_placed[sem6_features].values)
    y_test_reg = test_placed['package_offered_lpa'].values
    
    rf_reg = RandomForestRegressor(n_estimators=120, max_depth=10, random_state=42)
    gbr_reg = GradientBoostingRegressor(n_estimators=100, max_depth=4, learning_rate=0.08, random_state=42)
    xgb_reg = XGBRegressor(n_estimators=100, max_depth=4, learning_rate=0.08, random_state=42)
    
    salary_ensemble = VotingRegressor(
        estimators=[('rf', rf_reg), ('gbr', gbr_reg), ('xgb', xgb_reg)]
    )
    salary_ensemble.fit(X_train_reg, y_train_reg)
    reg_preds = salary_ensemble.predict(X_test_reg)
    
    mae = mean_absolute_error(y_test_reg, reg_preds)
    rmse = np.sqrt(mean_squared_error(y_test_reg, reg_preds))
    r2 = r2_score(y_test_reg, reg_preds)
    print(f"Salary Regressor Performance: MAE = ₹{mae:.2f}L | RMSE = ₹{rmse:.2f}L | R² = {r2:.4f}")
    
    with open(os.path.join(models_dir, 'salary_regressor_metrics.json'), 'w') as f:
        json.dump({
            'mae_lpa': round(float(mae), 3),
            'rmse_lpa': round(float(rmse), 3),
            'r2_score': round(float(r2), 4)
        }, f, indent=4)
        
    joblib.dump(salary_ensemble, os.path.join(models_dir, 'salary_regressor_sem6.pkl'))
    
    # ---------------- 3. PROGRESSIVE SEMESTER PREDICTION ----------------
    progressive_results = []
    print("\n--- Progressive Semester Prediction (Sem 3 -> Sem 6) ---")
    semester_models = {}
    semester_scalers = {}
    
    for sem_name, feat_cols in SEMESTER_FEATURES.items():
        s_scaler = StandardScaler()
        X_tr = s_scaler.fit_transform(df_train[feat_cols].values)
        X_te = s_scaler.transform(df_test[feat_cols].values)
        
        X_tr_sm, y_tr_sm = smote.fit_resample(X_tr, y_train)
        
        # Progressive XGBoost model
        xgb_sem = XGBClassifier(n_estimators=120, max_depth=5, learning_rate=0.08, random_state=42, eval_metric='mlogloss')
        xgb_sem.fit(X_tr_sm, y_tr_sm)
        xgb_preds = xgb_sem.predict(X_te)
        
        rf_sem = RandomForestClassifier(n_estimators=120, max_depth=10, random_state=42)
        rf_sem.fit(X_tr_sm, y_tr_sm)
        rf_preds = rf_sem.predict(X_te)
        
        progressive_results.append({
            'Semester': sem_name,
            'Features_Count': len(feat_cols),
            'RF_Accuracy': round(accuracy_score(y_test, rf_preds) * 100, 2),
            'RF_Macro_F1': round(f1_score(y_test, rf_preds, average='macro'), 4),
            'RF_At_Risk_Recall': round(recall_score(y_test == 0, rf_preds == 0) * 100, 2),
            'XGB_Accuracy': round(accuracy_score(y_test, xgb_preds) * 100, 2),
            'XGB_Macro_F1': round(f1_score(y_test, xgb_preds, average='macro'), 4),
            'XGB_At_Risk_Recall': round(recall_score(y_test == 0, xgb_preds == 0) * 100, 2)
        })
        
        semester_models[sem_name] = xgb_sem
        semester_scalers[sem_name] = s_scaler
        
        print(f"[{sem_name}] Features: {len(feat_cols)} | XGB Acc: {accuracy_score(y_test, xgb_preds)*100:.2f}% | At-Risk Recall: {recall_score(y_test == 0, xgb_preds == 0)*100:.2f}%")
        
    progressive_df = pd.DataFrame(progressive_results)
    progressive_df.to_csv(os.path.join(models_dir, 'progressive_semester_metrics.csv'), index=False)
    
    # ---------------- 4. SERIALIZATION ----------------
    joblib.dump(fitted_models['XGBoost (Tuned)'], os.path.join(models_dir, 'best_xgboost_sem6.pkl'))
    joblib.dump(fitted_models['Random Forest (Tuned)'], os.path.join(models_dir, 'best_rf_sem6.pkl'))
    joblib.dump(fitted_models['Voting Ensemble (XGB+RF+MLP)'], os.path.join(models_dir, 'best_voting_ensemble_sem6.pkl'))
    joblib.dump(fitted_models['Stacking Ensemble'], os.path.join(models_dir, 'best_stacking_ensemble_sem6.pkl'))
    joblib.dump(scaler, os.path.join(models_dir, 'scaler_sem6.pkl'))
    joblib.dump(semester_models, os.path.join(models_dir, 'semester_models.pkl'))
    joblib.dump(semester_scalers, os.path.join(models_dir, 'semester_scalers.pkl'))
    
    # Save feature importances from tuned XGBoost
    importances = fitted_models['XGBoost (Tuned)'].feature_importances_
    feat_imp_df = pd.DataFrame({
        'Feature': sem6_features,
        'Importance': importances
    }).sort_values(by='Importance', ascending=False)
    feat_imp_df.to_csv(os.path.join(models_dir, 'feature_importances.csv'), index=False)
    
    # Metadata for app
    with open(os.path.join(models_dir, 'features_metadata.json'), 'w') as f:
        json.dump({
            'semester_features': SEMESTER_FEATURES,
            'target_map': TARGET_MAP,
            'inv_target_map': INV_TARGET_MAP,
            'new_features_summary': {
                'technical_portfolio': ['github_commits', 'leetcode_rating', 'hackathons_won'],
                'mock_interviews': ['mock_interview_tech_score', 'mock_interview_hr_score', 'soft_skills_rating'],
                'salary_regression': 'package_offered_lpa'
            }
        }, f, indent=4)
        
    print("\n✅ Training complete! All tuned models, ensembles, regressor, and metadata persisted to models/")

if __name__ == '__main__':
    train_and_evaluate()
