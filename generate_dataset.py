"""
Dataset Generator for Student Placement & Performance Prediction System
Generates longitudinal multi-batch dataset following the literature framework:
- Cohorts across Batches (2021, 2022, 2023, 2024)
- Specialized Branches: AIML, AIDS, Cybersecurity, Robotics & Automation, CSE, IT, ECE, Mech
- Academic Progression (10th, 12th, Sem 1-6 CGPA, Backlogs)
- Behavioural & Engagement Metrics (Attendance, LMS Logins, Submission Rate, Library Hours)
- Technical Portfolio (GitHub Commits, LeetCode Rating, Hackathons Won)
- Mock Interview & Soft Skills (Tech Mock Score, HR Mock Score, Soft Skills Rating)
- Employability & Skills (Coding Score, Aptitude, Communication, Internships, Certifications)
- Excludes sensitive attributes (Gender, Ethnicity) for fairness & ethics
- Targets:
  * Placement Category (Dream / Core / Mass Recruiter / Not Placed)
  * At-Risk Flag (0 = Safe, 1 = At-Risk)
  * Expected Package LPA (Salary Regression Target in Lakhs Per Annum)
"""

import numpy as np
import pandas as pd
import os

DEPARTMENTS = [
    'AI & Machine Learning (AIML)',
    'AI & Data Science (AIDS)',
    'Cybersecurity',
    'Robotics & Automation',
    'Computer Science',
    'Information Tech',
    'Electronics & Comm',
    'Mechanical'
]

def generate_student_data(n_samples=3200, seed=42):
    np.random.seed(seed)
    
    # 4 distinct batches for temporal split validation
    batches = np.random.choice([2021, 2022, 2023, 2024], size=n_samples, p=[0.25, 0.25, 0.25, 0.25])
    departments = np.random.choice(
        DEPARTMENTS,
        size=n_samples,
        p=[0.18, 0.16, 0.14, 0.12, 0.18, 0.10, 0.07, 0.05]
    )
    
    student_ids = [f"STU{batch}{i:04d}" for i, batch in enumerate(batches)]
    
    # Latent base capability factors
    latent_capability = np.random.normal(loc=0.0, scale=1.0, size=n_samples)
    latent_diligence = np.random.normal(loc=0.0, scale=1.0, size=n_samples)
    
    # Prior Academics (10th & 12th percentage)
    tenth_pct = np.clip(72 + 8.5 * latent_capability + np.random.normal(0, 4.5, n_samples), 50.0, 99.5)
    twelfth_pct = np.clip(70 + 9.0 * latent_capability + np.random.normal(0, 5.0, n_samples), 48.0, 99.0)
    
    # Semester GPAs (1 to 6) evolving over time
    sem1_gpa = np.clip(6.8 + 0.9 * latent_capability + 0.5 * latent_diligence + np.random.normal(0, 0.6, n_samples), 4.0, 10.0)
    sem2_gpa = np.clip(0.6 * sem1_gpa + 0.4 * (6.8 + 0.8 * latent_capability + 0.6 * latent_diligence) + np.random.normal(0, 0.45, n_samples), 4.0, 10.0)
    sem3_gpa = np.clip(0.7 * sem2_gpa + 0.3 * (6.7 + 0.9 * latent_capability + 0.5 * latent_diligence) + np.random.normal(0, 0.4, n_samples), 4.0, 10.0)
    sem4_gpa = np.clip(0.7 * sem3_gpa + 0.3 * (6.8 + 0.9 * latent_capability + 0.5 * latent_diligence) + np.random.normal(0, 0.4, n_samples), 4.0, 10.0)
    sem5_gpa = np.clip(0.7 * sem4_gpa + 0.3 * (7.0 + 0.85 * latent_capability + 0.55 * latent_diligence) + np.random.normal(0, 0.4, n_samples), 4.0, 10.0)
    sem6_gpa = np.clip(0.7 * sem5_gpa + 0.3 * (7.1 + 0.85 * latent_capability + 0.6 * latent_diligence) + np.random.normal(0, 0.38, n_samples), 4.0, 10.0)
    
    # Cumulative CGPA (up to Sem 6)
    cumulative_cgpa = (sem1_gpa + sem2_gpa + sem3_gpa + sem4_gpa + sem5_gpa + sem6_gpa) / 6.0
    
    # Backlogs
    backlog_prob = np.clip(0.35 - 0.04 * cumulative_cgpa + 0.1 * (latent_diligence < -0.5), 0.02, 0.7)
    has_backlogs = np.random.binomial(1, backlog_prob)
    current_backlogs = np.where(has_backlogs == 1, np.random.choice([1, 2, 3, 4], size=n_samples, p=[0.55, 0.25, 0.15, 0.05]), 0)
    history_of_backlogs = current_backlogs + np.random.choice([0, 1, 2], size=n_samples, p=[0.65, 0.25, 0.10])
    
    # Behavioural & Engagement Metrics
    attendance_pct = np.clip(78 + 6.5 * latent_diligence + np.random.normal(0, 5.0, n_samples), 55.0, 99.5)
    lms_logins_weekly = np.clip(np.round(14 + 5.0 * latent_diligence + np.random.normal(0, 3.5, n_samples)), 2, 35).astype(int)
    assignment_submission_rate = np.clip(82 + 8.0 * latent_diligence + np.random.normal(0, 6.0, n_samples), 45.0, 100.0)
    library_hours_weekly = np.clip(np.round(4.5 + 2.5 * latent_diligence + np.random.normal(0, 2.0, n_samples)), 0, 20).astype(int)
    extracurricular_events = np.clip(np.round(2.5 + np.random.normal(0, 1.8, n_samples)), 0, 8).astype(int)
    
    # Employability & Skill Assessments
    # Tech boost for CS, AIML, AIDS, Cybersecurity, and Robotics
    tech_boost = np.where(
        np.isin(departments, ['AI & Machine Learning (AIML)', 'AI & Data Science (AIDS)', 'Computer Science', 'Information Tech']),
        8.0,
        np.where(departments == 'Cybersecurity', 7.0, np.where(departments == 'Robotics & Automation', 6.0, 0.0))
    )
    
    coding_score = np.clip(
        55 + 12.0 * latent_capability + 6.0 * latent_diligence + tech_boost + np.random.normal(0, 8.5, n_samples),
        15.0, 100.0
    )
    aptitude_score = np.clip(
        58 + 14.0 * latent_capability + 4.0 * latent_diligence + np.random.normal(0, 8.5, n_samples),
        20.0, 100.0
    )
    communication_score = np.clip(
        6.2 + 0.8 * latent_diligence + 0.3 * (extracurricular_events / 2.0) + np.random.normal(0, 1.0, n_samples),
        2.5, 10.0
    )
    
    # Technical Portfolio
    github_commits = np.clip(
        np.round(50 + 55 * (coding_score / 100.0) * (latent_diligence + 2.0) + tech_boost * 4 + np.random.normal(0, 25, n_samples)),
        0, 550
    ).astype(int)
    
    leetcode_rating = np.clip(
        np.round(1200 + 9.5 * coding_score + 100 * latent_capability + np.random.normal(0, 45, n_samples)),
        1100, 2450
    ).astype(int)
    
    hackathon_prob = np.clip(0.12 + 0.003 * coding_score + 0.05 * (extracurricular_events > 3), 0.02, 0.8)
    hackathons_won = np.clip(np.random.poisson(hackathon_prob * 1.6), 0, 5)
    
    # Mock Interview & Soft Skills Ratings
    mock_interview_tech = np.clip(
        np.round(0.65 * coding_score + 1.8 * communication_score + 8 * latent_capability + np.random.normal(0, 6.0, n_samples)),
        20.0, 99.0
    )
    mock_interview_hr = np.clip(
        np.round(0.3 * aptitude_score + 4.5 * communication_score + 10 * latent_diligence + np.random.normal(0, 5.0, n_samples)),
        25.0, 99.0
    )
    soft_skills_rating = np.clip(
        np.round(2.5 + 0.15 * communication_score + 0.015 * mock_interview_hr + np.random.normal(0, 0.35, n_samples), 1),
        1.0, 5.0
    )
    
    # Technical Certifications & Internships
    cert_prob = np.clip(0.3 + 0.15 * latent_diligence + 0.1 * (coding_score > 65), 0.05, 0.85)
    certifications_count = np.clip(np.random.poisson(cert_prob * 2.2), 0, 6)
    
    internship_prob = np.clip(0.15 + 0.08 * (cumulative_cgpa > 7.5) + 0.12 * (coding_score > 70) + 0.08 * (certifications_count > 0), 0.05, 0.8)
    internships_count = np.clip(np.random.poisson(internship_prob * 1.5), 0, 4)
    
    # Composite Placement Index
    comp_score = (
        0.20 * (cumulative_cgpa * 10) +
        0.22 * coding_score +
        0.12 * aptitude_score +
        0.08 * (communication_score * 10) +
        0.08 * (mock_interview_tech) +
        0.06 * (mock_interview_hr) +
        0.08 * (internships_count * 15) +
        0.04 * (certifications_count * 8) +
        0.04 * (hackathons_won * 10) +
        0.04 * (github_commits / 10.0) +
        0.04 * attendance_pct -
        8.0 * current_backlogs +
        np.random.normal(0, 3.2, n_samples)
    )
    
    placement_category = []
    at_risk_flag = []
    package_offered_lpa = []
    
    for i in range(n_samples):
        sc = comp_score[i]
        c_back = current_backlogs[i]
        cg = cumulative_cgpa[i]
        code = coding_score[i]
        lc = leetcode_rating[i]
        
        # Placement classification boundaries
        if c_back >= 2 or cg < 5.5 or sc < 50.0:
            tier = "Not Placed"
            risk = 1
            lpa = 0.0
        elif sc >= 72.0 and code >= 65.0 and c_back == 0 and cg >= 7.2:
            tier = "Dream / Super Dream"
            risk = 0
            base_lpa = 16.0 + 0.018 * (lc - 1500) + 2.5 * hackathons_won[i] + 1.8 * (cg - 7.5) + np.random.normal(0, 2.0)
            lpa = np.clip(base_lpa, 15.0, 48.0)
        elif sc >= 60.0 and c_back <= 1 and cg >= 6.1:
            tier = "Core Engineering"
            risk = 0
            base_lpa = 7.0 + 0.08 * (code - 50) + 0.9 * (cg - 6.0) + 0.7 * internships_count[i] + np.random.normal(0, 0.8)
            lpa = np.clip(base_lpa, 6.8, 15.0)
        elif sc >= 50.0 and c_back <= 1 and cg >= 5.5:
            tier = "Mass Recruiter"
            risk = 0
            base_lpa = 3.8 + 0.03 * (code - 40) + 0.3 * (cg - 5.5) + np.random.normal(0, 0.4)
            lpa = np.clip(base_lpa, 3.5, 6.5)
        else:
            tier = "Not Placed"
            risk = 1
            lpa = 0.0
            
        placement_category.append(tier)
        at_risk_flag.append(risk)
        package_offered_lpa.append(np.round(lpa, 2))
        
    df = pd.DataFrame({
        'student_id': student_ids,
        'batch_year': batches,
        'department': departments,
        'tenth_percentage': np.round(tenth_pct, 2),
        'twelfth_percentage': np.round(twelfth_pct, 2),
        'sem1_gpa': np.round(sem1_gpa, 2),
        'sem2_gpa': np.round(sem2_gpa, 2),
        'sem3_gpa': np.round(sem3_gpa, 2),
        'sem4_gpa': np.round(sem4_gpa, 2),
        'sem5_gpa': np.round(sem5_gpa, 2),
        'sem6_gpa': np.round(sem6_gpa, 2),
        'cumulative_cgpa': np.round(cumulative_cgpa, 2),
        'current_backlogs': current_backlogs,
        'history_of_backlogs': history_of_backlogs,
        'attendance_percentage': np.round(attendance_pct, 2),
        'lms_logins_weekly': lms_logins_weekly,
        'assignment_submission_rate': np.round(assignment_submission_rate, 2),
        'library_hours_weekly': library_hours_weekly,
        'extracurricular_events': extracurricular_events,
        'coding_score': np.round(coding_score, 2),
        'aptitude_score': np.round(aptitude_score, 2),
        'communication_score': np.round(communication_score, 2),
        'github_commits': github_commits,
        'leetcode_rating': leetcode_rating,
        'hackathons_won': hackathons_won,
        'mock_interview_tech_score': np.round(mock_interview_tech, 1),
        'mock_interview_hr_score': np.round(mock_interview_hr, 1),
        'soft_skills_rating': soft_skills_rating,
        'certifications_count': certifications_count,
        'internships_count': internships_count,
        'package_offered_lpa': package_offered_lpa,
        'at_risk_flag': at_risk_flag,
        'placement_category': placement_category
    })
    
    return df

if __name__ == '__main__':
    data_dir = os.path.join(os.path.dirname(__file__), 'data')
    os.makedirs(data_dir, exist_ok=True)
    df = generate_student_data(n_samples=3200, seed=42)
    output_path = os.path.join(data_dir, 'student_placement_data.csv')
    df.to_csv(output_path, index=False)
    print(f"Generated {len(df)} student records saved to {output_path}")
    print("\nDepartment Representation:")
    print(df['department'].value_counts())
    
    sample_batch = df[df['batch_year'] == 2024].head(50).copy()
    sample_batch_path = os.path.join(data_dir, 'sample_test_batch.csv')
    sample_batch.to_csv(sample_batch_path, index=False)
    print(f"\nSample test batch saved to {sample_batch_path}")
