from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List, Dict, Any
from backend.app.database import get_db
from backend.app.models import User, Profile, CareerRole
from backend.app.services.auth_service import get_current_user

router = APIRouter(prefix="/api/career", tags=["Career Guidance"])

@router.get("/roles")
def get_career_roles(db: Session = Depends(get_db)):
    roles = db.query(CareerRole).all()
    out = []
    for r in roles:
        out.append({
            "id": r.id,
            "title": r.title,
            "category": r.category,
            "description": r.description,
            "avg_salary": r.avg_salary,
            "demand_level": r.demand_level,
            "required_skills": [s.strip() for s in r.required_skills.split(",") if s.strip()],
            "common_technologies": [t.strip() for t in r.common_technologies.split(",") if t.strip()],
            "typical_responsibilities": [resp.strip() for resp in r.typical_responsibilities.split(";") if resp.strip()],
            "suggested_projects": [p.strip() for p in r.suggested_projects.split(";") if p.strip()]
        })
    return out

@router.get("/readiness")
def get_job_readiness_breakdown(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    profile = db.query(Profile).filter(Profile.user_id == current_user.id).first()
    target_role = profile.target_role if profile and profile.target_role else "Software Developer"
    
    user_skills_count = len(current_user.skills)
    user_projects_count = len(current_user.projects)
    user_exp_count = len(current_user.experiences)
    
    # Calculate score metrics
    skill_score = min(100.0, max(30.0, user_skills_count * 16.0))
    proj_score = min(100.0, max(40.0, user_projects_count * 35.0))
    resume_score = 82.0
    exp_score = min(100.0, max(50.0, user_exp_count * 40.0 + 50.0))
    interview_score = 70.0
    
    overall_readiness = round(
        (skill_score * 0.30) +
        (proj_score * 0.20) +
        (resume_score * 0.20) +
        (exp_score * 0.15) +
        (interview_score * 0.15),
        1
    )
    
    return {
        "target_role": target_role,
        "overall_readiness": overall_readiness,
        "components": {
            "skills": {"score": round(skill_score, 1), "weight": "30%", "detail": f"{user_skills_count} skills added"},
            "projects": {"score": round(proj_score, 1), "weight": "20%", "detail": f"{user_projects_count} portfolio projects"},
            "resume": {"score": round(resume_score, 1), "weight": "20%", "detail": "ATS score benchmark"},
            "experience": {"score": round(exp_score, 1), "weight": "15%", "detail": f"{user_exp_count} logged experiences"},
            "interview": {"score": round(interview_score, 1), "weight": "15%", "detail": "Mock interview prep score"}
        }
    }
