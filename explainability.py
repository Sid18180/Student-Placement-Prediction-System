"""
Enhanced Explainability & Actionable Recommendation Engine
Provides:
1. SHAP-based and Tree-based Feature Attribution for Individual Predictions
2. Prescriptive Improvement Recommendations tailored to Academic, Behavioural, Portfolio & Interview metrics
3. What-if Scenario Simulator helper
"""

import numpy as np
import pandas as pd
import shap

def explain_prediction(model, scaler, input_df, feature_names, predicted_class_idx):
    """
    Computes feature contribution / SHAP values for an individual prediction.
    """
    X_scaled = scaler.transform(input_df[feature_names].values)
    
    try:
        # Check if model has tree explainer support
        explainer = shap.TreeExplainer(model)
        shap_values = explainer.shap_values(X_scaled)
        
        if isinstance(shap_values, list):
            class_shap = shap_values[predicted_class_idx][0]
        elif len(shap_values.shape) == 3:
            class_shap = shap_values[0, :, predicted_class_idx]
        else:
            class_shap = shap_values[0]
            
        contributions = pd.DataFrame({
            'Feature': feature_names,
            'Value': input_df[feature_names].values[0],
            'SHAP_Impact': class_shap
        }).sort_values(by='SHAP_Impact', key=abs, ascending=False)
        
        return contributions
    except Exception:
        # Fallback to feature importance * normalized deviation
        importances = getattr(model, 'feature_importances_', np.ones(len(feature_names)) / len(feature_names))
        deviations = X_scaled[0]
        impacts = importances * deviations
        
        contributions = pd.DataFrame({
            'Feature': feature_names,
            'Value': input_df[feature_names].values[0],
            'SHAP_Impact': impacts
        }).sort_values(by='SHAP_Impact', key=abs, ascending=False)
        return contributions

def generate_recommendations(student_data, predicted_class, at_risk_flag):
    """
    Generates actionable, prioritized recommendations based on student's profile.
    Analyzes:
    - Academic Standing (Backlogs, CGPA)
    - Technical Portfolio (LeetCode, GitHub, Hackathons)
    - Interview Readiness (Tech Mock, HR Mock, Soft Skills)
    - Industry Exposure (Internships, Certifications)
    - Institutional Engagement (Attendance)
    """
    recs = []
    
    # 1. Backlogs (Highest priority blocker)
    backlogs = student_data.get('current_backlogs', 0)
    if backlogs > 0:
        recs.append({
            'priority': 'CRITICAL',
            'category': 'Academic Remediation',
            'issue': f'{backlogs} Active Backlog(s) Detected',
            'action': 'Prioritize clearing all standing arrears in the upcoming supplementary examination. Most Tier-1, Core, and MNC recruiters enforce a strict zero-backlog eligibility filter during campus screening.'
        })
        
    # 2. CGPA
    cgpa = student_data.get('cumulative_cgpa', student_data.get('sem3_gpa', 7.0))
    if cgpa < 6.0:
        recs.append({
            'priority': 'HIGH',
            'category': 'Academic Performance',
            'issue': f'CGPA ({cgpa:.2f}) is below standard placement eligibility cutoff (6.0+)',
            'action': 'Focus on high-credit core theory courses in forthcoming semester exams and target internal assessments to lift overall CGPA above 6.5.'
        })
    elif cgpa < 7.2 and predicted_class in ['Mass Recruiter', 'Not Placed']:
        recs.append({
            'priority': 'MEDIUM',
            'category': 'Academic Performance',
            'issue': f'CGPA ({cgpa:.2f}) limits access to Core and Dream recruiters',
            'action': 'Aim for GPA >= 7.5 in remaining semesters to unlock Tier-1 and product companies requiring 7.0+ or 7.5+ cutoffs.'
        })
        
    # 3. LeetCode & Competitive Coding
    leetcode = student_data.get('leetcode_rating', 1300)
    coding = student_data.get('coding_score', 50)
    if leetcode < 1450 or coding < 55:
        recs.append({
            'priority': 'HIGH',
            'category': 'Technical Problem Solving',
            'issue': f'LeetCode contest rating ({leetcode}) and coding assessment ({coding:.1f}/100) are below hiring benchmarks',
            'action': 'Commit to solving 2 medium DSA problems daily across Arrays, Graphs, Trees, and Dynamic Programming. Target reaching 1600+ contest rating on LeetCode/CodeChef.'
        })
    elif leetcode < 1750 and predicted_class != 'Dream / Super Dream':
        recs.append({
            'priority': 'MEDIUM',
            'category': 'Technical Problem Solving',
            'issue': f'LeetCode rating ({leetcode}) is strong for mass/core hiring, but below product firm bar (1750+)',
            'action': 'Participate in weekly timed contests and master advanced topics like Segment Trees, Disjoint Set Union, and System Design fundamentals.'
        })
        
    # 4. Technical Mock Interview
    mock_tech = student_data.get('mock_interview_tech_score', 60)
    if mock_tech < 65:
        recs.append({
            'priority': 'HIGH',
            'category': 'Technical Interview Readiness',
            'issue': f'Technical Mock Interview score ({mock_tech:.1f}/100) indicates live coding and communication hurdles',
            'action': 'Practice peer-to-peer live mock interviews on Pramp or Interviewing.io. Focus on thinking aloud, stating time/space complexities, and handling edge cases.'
        })
        
    # 5. HR Mock Interview & Soft Skills
    mock_hr = student_data.get('mock_interview_hr_score', 65)
    soft_skills = student_data.get('soft_skills_rating', 3.0)
    if mock_hr < 65 or soft_skills < 3.2:
        recs.append({
            'priority': 'MEDIUM',
            'category': 'Behavioral & HR Prep',
            'issue': f'HR Mock Interview ({mock_hr:.1f}/100) or Soft Skills rating ({soft_skills:.1f}/5.0) needs polish',
            'action': 'Structure behavioral answers using the STAR technique (Situation, Task, Action, Result). Practice responses to "Tell me about yourself", conflict resolution, and leadership questions.'
        })
        
    # 6. GitHub Portfolio & Hackathons
    github = student_data.get('github_commits', 50)
    hackathons = student_data.get('hackathons_won', 0)
    if github < 75 and hackathons == 0:
        recs.append({
            'priority': 'MEDIUM',
            'category': 'Portfolio & Proof-of-Work',
            'issue': f'Low visible open-source / project commits ({github} commits, 0 hackathon achievements)',
            'action': 'Build and deploy at least 2 production-grade full-stack / ML projects on GitHub with clean documentation, live demos, and unit tests.'
        })
        
    # 7. Internships & Industry Exposure
    internships = student_data.get('internships_count', 0)
    if internships == 0:
        recs.append({
            'priority': 'MEDIUM',
            'category': 'Industry Experience',
            'issue': 'No completed industry internships recorded',
            'action': 'Apply for summer/winter internships or open-source programs (GSoC, LFX, Hackathons) to validate real-world engineering capability on your resume.'
        })
        
    # 8. Attendance & Discipline
    attendance = student_data.get('attendance_percentage', 80)
    if attendance < 75.0:
        recs.append({
            'priority': 'HIGH',
            'category': 'Institutional Eligibility',
            'issue': f'Attendance ({attendance:.1f}%) is below the mandatory 75% placement cell threshold',
            'action': 'Immediately attend all remaining lectures and lab practicals to clear institutional debarment risks.'
        })
        
    # 9. Certifications & Branch Specialization Guidance
    certs = student_data.get('certifications_count', 0)
    dept = student_data.get('department', '')
    
    if certs == 0:
        if 'AIML' in dept:
            cert_tip = 'Obtain industry-recognized credentials in Deep Learning (e.g., DeepLearning.AI TensorFlow Developer, AWS Certified Machine Learning Specialist, or Hugging Face course certs).'
        elif 'AIDS' in dept:
            cert_tip = 'Earn recognized data credentials (e.g., Databricks Certified Associate Data Scientist, Google Professional Data Engineer, or Microsoft Power BI Data Analyst).'
        elif 'Cybersecurity' in dept:
            cert_tip = 'Pursue foundational security credentials such as CompTIA Security+, CEH (Certified Ethical Hacker), or eJPT (Junior Penetration Tester).'
        elif 'Robotics' in dept:
            cert_tip = 'Target embedded systems & robotics credentials (e.g., ROS Basics by Construct, Arm Embedded Developer, or Certified LabVIEW Associate).'
        else:
            cert_tip = 'Obtain recognized entry-level credentials (e.g., AWS Certified Solutions Architect, Azure Fundamentals AZ-900, or Kubernetes CKA).'
            
        recs.append({
            'priority': 'LOW',
            'category': 'Branch Domain Certifications',
            'issue': f'No technical certifications recorded for {dept or "Candidate"}',
            'action': cert_tip
        })
        
    # 10. Branch-Specific Domain Advisory
    if 'AIML' in dept and student_data.get('github_commits', 0) < 150:
        recs.append({
            'priority': 'MEDIUM',
            'category': 'AIML Specialization',
            'issue': 'Limited public GenAI / Deep Learning repositories',
            'action': 'Build and showcase applied AI projects: e.g., Fine-tuning LLMs with LoRA, Retrieval-Augmented Generation (RAG) apps, or Object Detection models deployed via FastAPI/Streamlit.'
        })
    elif 'Cybersecurity' in dept and student_data.get('hackathons_won', 0) == 0:
        recs.append({
            'priority': 'MEDIUM',
            'category': 'Cybersecurity Proof of Work',
            'issue': 'No recorded Capture-The-Flag (CTF) or Bug Bounty achievements',
            'action': 'Actively play in collegiate CTFs on CTFtime, complete TryHackMe / HackTheBox machines, and document vulnerability write-ups on GitHub.'
        })
    elif 'Robotics' in dept and student_data.get('internships_count', 0) == 0:
        recs.append({
            'priority': 'MEDIUM',
            'category': 'Robotics Hardware/Software Proof',
            'issue': 'Hands-on embedded / robotics hardware experience needed',
            'action': 'Implement simulation projects in ROS2/Gazebo or build IoT / autonomous robot prototypes integrating microcontrollers (ESP32/STM32) and computer vision.'
        })
        
    if not recs:
        recs.append({
            'priority': 'INFO',
            'category': 'Sustained Excellence',
            'issue': 'Candidate profile meets or exceeds all core recruitment criteria',
            'action': 'Maintain high performance, mentor peers, and focus on high-difficulty system design and technical depth for Top Tier offers.'
        })
        
    return recs
