"""
Resume ATS Compatibility Analyzer & Bullet Point Enhancement Engine.
"""
import re
from typing import Dict, Any, List
from ml.taxonomy import extract_skills_from_text, SKILL_TAXONOMY

ROLE_KEYWORDS = {
    "Software Developer": ["git", "agile", "rest api", "unit testing", "code review", "databases", "data structures", "algorithms", "debugging"],
    "Machine Learning Engineer": ["model training", "hyperparameter tuning", "cross validation", "feature engineering", "neural networks", "model deployment", "evaluation metrics", "scikit-learn", "deep learning"],
    "Data Scientist": ["exploratory data analysis", "statistical modeling", "a/b testing", "data visualization", "pandas", "data cleaning", "hypothesis testing", "machine learning"],
    "Frontend Developer": ["responsive design", "component architecture", "state management", "cross-browser compatibility", "tailwind", "ui/ux", "web performance", "dom manipulation"],
    "Backend Developer": ["microservices", "authentication", "database indexing", "orm", "api design", "caching", "docker", "scalability", "security"]
}

BULLET_IMPROVEMENTS_TEMPLATES = [
    {
        "trigger": ["made a website", "created a website", "built a website"],
        "weak": "Made a website using Python and HTML.",
        "improved": "Engineered a scalable full-stack web application utilizing Flask and PostgreSQL, implementing JWT authentication and improving user accessibility by 40%.",
        "reason": "Replaced weak verb 'made' with strong action verb 'Engineered', added specific tech stack details, and quantified business impact."
    },
    {
        "trigger": ["worked on machine learning", "did ml project", "used python for ml"],
        "weak": "Worked on a machine learning project to predict prices.",
        "improved": "Developed an end-to-end Machine Learning pipeline in Python using Scikit-Learn to forecast real estate market prices, achieving an 89% R² accuracy score.",
        "reason": "Specified ML pipeline architecture, library name, and concrete performance metric."
    },
    {
        "trigger": ["responsible for database", "handled sql queries"],
        "weak": "Responsible for writing SQL queries and database.",
        "improved": "Optimized complex PostgreSQL database queries and indexing strategies, reducing query latency by 35% across high-frequency API endpoints.",
        "reason": "Demonstrated technical depth (indexing/latency reduction) and measurable optimization results."
    },
    {
        "trigger": ["helped in team project", "did testing"],
        "weak": "Helped the team test the software and fix bugs.",
        "improved": "Spearheaded automated integration testing with PyTest, identifying 25+ critical bugs prior to production deployment and increasing test coverage to 85%.",
        "reason": "Highlighted leadership ('Spearheaded'), specific testing tools, and quantitative coverage metrics."
    }
]

def analyze_resume_ats(resume_text: str, target_role: str = "Software Developer") -> Dict[str, Any]:
    """Analyzes resume text for ATS score, missing role keywords, and enhancement recommendations."""
    if not resume_text or len(resume_text.strip()) < 20:
        return {
            "ats_score": 45.0,
            "formatting_score": 60,
            "keyword_match_score": 40,
            "extracted_skills": [],
            "missing_keywords": ["Git", "REST APIs", "SQL", "Unit Testing"],
            "suggestions": ["Upload a standard text resume or complete your profile details to receive an in-depth ATS evaluation."],
            "bullet_improvements": BULLET_IMPROVEMENTS_TEMPLATES
        }
        
    extracted_skills = extract_skills_from_text(resume_text)
    
    # Calculate Keyword Match Score
    role_kw = ROLE_KEYWORDS.get(target_role, ROLE_KEYWORDS["Software Developer"])
    text_lower = resume_text.lower()
    
    found_kw = [kw for kw in role_kw if kw in text_lower]
    missing_kw = [kw for kw in role_kw if kw not in text_lower]
    
    kw_score = (len(found_kw) / len(role_kw)) * 100.0 if role_kw else 70.0
    
    # Calculate Formatting & Structure Score
    formatting_score = 100.0
    suggestions = []
    
    if "education" not in text_lower and "degree" not in text_lower:
        formatting_score -= 15
        suggestions.append("Explicitly add an 'Education' section heading for ATS parser detection.")
    if "project" not in text_lower and "projects" not in text_lower:
        formatting_score -= 15
        suggestions.append("Add a dedicated 'Projects' section highlighting technical stack and github links.")
    if "experience" not in text_lower and "internship" not in text_lower and "work" not in text_lower:
        formatting_score -= 10
        suggestions.append("Include an 'Experience' or 'Internships' section even for fresher roles.")
    if len(extracted_skills) < 4:
        suggestions.append("Include a clear 'Skills' section listing technical languages, frameworks, and tools.")
        
    ats_score = round((kw_score * 0.5) + (formatting_score * 0.3) + (min(100.0, len(extracted_skills) * 12.0) * 0.2), 1)
    
    # Select bullet improvements
    improvements = []
    for tmpl in BULLET_IMPROVEMENTS_TEMPLATES:
        for trig in tmpl["trigger"]:
            if trig in text_lower:
                improvements.append(tmpl)
                break
    if not improvements:
        improvements = BULLET_IMPROVEMENTS_TEMPLATES[:2]
        
    return {
        "ats_score": min(98.0, max(25.0, ats_score)),
        "formatting_score": max(40, int(formatting_score)),
        "keyword_match_score": round(kw_score, 1),
        "extracted_skills": extracted_skills,
        "found_keywords": [k.title() for k in found_kw],
        "missing_keywords": [k.title() for k in missing_kw],
        "suggestions": suggestions or ["Your resume has good structural formatting and relevant role keywords!"],
        "bullet_improvements": improvements
    }
