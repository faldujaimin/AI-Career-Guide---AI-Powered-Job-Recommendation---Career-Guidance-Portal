import json
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List, Dict, Any
from backend.app.database import get_db
from backend.app.models import User, Profile, Job, Company, UserSkill
from backend.app.services.auth_service import get_current_user
from backend.app.routes.jobs import format_job_dict
from ml.recommender import evaluate_job_match
from ml.taxonomy import normalize_skill

router = APIRouter(prefix="/api/recommendations", tags=["Recommendations"])

DEFAULT_STARTER_SKILLS = ["Python", "SQL", "Git", "REST API", "React"]

@router.get("/dashboard")
def get_recommendation_dashboard(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    profile = db.query(Profile).filter(Profile.user_id == current_user.id).first()
    if not profile:
        profile = Profile(user_id=current_user.id, target_role="Software Developer")
        db.add(profile)
        db.commit()
        db.refresh(profile)
        
    skills = [s.skill_name for s in current_user.skills]
    
    # Auto-seed baseline skills if user has 0 skills
    if not skills:
        for sk in DEFAULT_STARTER_SKILLS:
            norm_sk = normalize_skill(sk)
            db.add(UserSkill(user_id=current_user.id, skill_name=norm_sk, proficiency="Intermediate"))
        db.commit()
        db.refresh(current_user)
        skills = [s.skill_name for s in current_user.skills]

    projects = [
        {
            "title": p.title,
            "technologies": p.technologies.split(",") if p.technologies else []
        } for p in current_user.projects
    ]
    
    interests = []
    if profile.interests:
        try:
            interests = json.loads(profile.interests)
        except Exception:
            interests = [i.strip() for i in profile.interests.split(",") if i.strip()]
            
    user_dict = {
        "full_name": current_user.full_name,
        "skills": skills,
        "degree": profile.degree or "B.Tech Computer Engineering",
        "branch": profile.branch or "Computer Science",
        "experience_level": profile.experience_level or "Fresher",
        "projects": projects,
        "interests": interests,
        "target_role": profile.target_role or "Software Developer",
        "bio": profile.bio or ""
    }
    
    jobs = db.query(Job).filter(Job.status == "Active").all()
    if not jobs:
        jobs = db.query(Job).all()

    recommendations = []
    for j in jobs:
        formatted_job = format_job_dict(j, db)
        match_result = evaluate_job_match(user_dict, formatted_job)
        
        rec_item = {
            **formatted_job,
            "overall_match": match_result["overall_match"],
            "breakdown": match_result["breakdown"],
            "matching_skills": match_result["matching_skills"],
            "missing_skills": match_result["missing_skills"],
            "reasons": match_result["reasons"]
        }
        recommendations.append(rec_item)
        
    # Sort descending by match score
    recommendations.sort(key=lambda x: x["overall_match"], reverse=True)
    
    # Calculate Profile Completion
    completion_checks = [
        bool(current_user.full_name),
        bool(profile.phone),
        bool(profile.degree),
        bool(skills),
        bool(projects),
        bool(profile.target_role),
        bool(profile.bio)
    ]
    completion = round((sum(completion_checks) / len(completion_checks)) * 100.0, 1)
    
    # Calculate Job Readiness Score
    top_score = recommendations[0]["overall_match"] if recommendations else 70.0
    readiness = round((top_score * 0.6) + (completion * 0.4), 1)
    
    return {
        "user_name": current_user.full_name,
        "target_role": profile.target_role or "Software Developer",
        "profile_completion": completion,
        "job_readiness": readiness,
        "total_skills_count": len(skills),
        "skills": skills,
        "recommended_jobs": recommendations
    }
