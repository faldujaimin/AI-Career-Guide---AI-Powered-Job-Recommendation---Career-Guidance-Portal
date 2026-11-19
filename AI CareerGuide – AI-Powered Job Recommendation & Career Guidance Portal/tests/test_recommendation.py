import pytest
from ml.taxonomy import normalize_skill, extract_skills_from_text
from ml.recommender import evaluate_job_match, calculate_skill_match
from ml.roadmap import generate_adaptive_roadmap

def test_taxonomy_normalization():
    assert normalize_skill("ML") == "Machine Learning"
    assert normalize_skill("python 3") == "Python"
    assert normalize_skill("React JS") == "React"
    assert normalize_skill("Postgres") == "PostgreSQL"

def test_skill_extraction():
    text = "Candidate has hands-on experience in Python 3, React.js, ML models, and Docker."
    skills = extract_skills_from_text(text)
    assert "Python" in skills
    assert "React" in skills
    assert "Machine Learning" in skills
    assert "Docker" in skills

def test_job_recommendation_scoring():
    user_profile = {
        "full_name": "Test User",
        "skills": ["Python", "SQL", "Flask", "Machine Learning"],
        "degree": "B.Tech Computer Science",
        "experience_level": "Fresher",
        "projects": [{"title": "ML System", "technologies": ["Python", "Flask"]}],
        "interests": ["AI/ML", "Backend Development"],
        "target_role": "Machine Learning Engineer"
    }
    
    job = {
        "id": 1,
        "title": "Machine Learning Engineer",
        "company_name": "Tech Corp AI",
        "category": "AI/ML",
        "required_skills": ["Python", "Machine Learning", "Scikit-Learn", "Docker"],
        "preferred_skills": ["Flask", "AWS"],
        "degree_req": "B.Tech Computer Science",
        "min_experience": 0.0,
        "job_desc": "Develop and deploy machine learning models using Python and Flask."
    }
    
    match_result = evaluate_job_match(user_profile, job)
    assert match_result["overall_match"] > 70.0
    assert "Python" in match_result["matching_skills"]
    assert "Machine Learning" in match_result["matching_skills"]
    assert "Docker" in match_result["missing_skills"]

def test_adaptive_roadmap():
    roadmap = generate_adaptive_roadmap("Machine Learning Engineer", ["Python", "SQL", "Git", "NumPy"])
    assert roadmap["target_role"] == "Machine Learning Engineer"
    assert len(roadmap["stages"]) > 0
    assert roadmap["stages"][0]["status"] == "Completed"
