import pytest
from backend.app.database import SessionLocal
from backend.app.models import Job, Company, User, Application, JobAlert
from backend.app.routes.jobs import format_job_dict
from backend.app.services.ai_service import generate_job_preparation_guide

def test_format_job_dict():
    db = SessionLocal()
    job = db.query(Job).first()
    assert job is not None
    job_dict = format_job_dict(job, db)
    assert "id" in job_dict
    assert "title" in job_dict
    assert "company_name" in job_dict
    assert "required_skills" in job_dict
    assert isinstance(job_dict["required_skills"], list)
    db.close()

def test_generate_job_preparation_guide():
    job_dict = {
        "title": "Machine Learning Engineer",
        "company_name": "Tech Corp AI",
        "required_skills": ["Python", "Machine Learning", "Docker", "PyTorch"]
    }
    user_dict = {
        "skills": ["Python", "SQL", "Flask"]
    }
    missing_skills = ["Machine Learning", "Docker", "PyTorch"]
    
    prep = generate_job_preparation_guide(job_dict, user_dict, missing_skills)
    assert "summary" in prep
    assert "priority_topics" in prep
    assert "mock_interview_questions" in prep
    assert len(prep["priority_topics"]) > 0
    assert len(prep["mock_interview_questions"]) == 3

def test_database_marketplace_entities():
    db = SessionLocal()
    companies = db.query(Company).all()
    jobs = db.query(Job).all()
    apps = db.query(Application).all()
    alerts = db.query(JobAlert).all()
    
    assert len(companies) >= 5
    assert len(jobs) >= 5
    assert len(apps) >= 1
    assert len(alerts) >= 1
    db.close()
