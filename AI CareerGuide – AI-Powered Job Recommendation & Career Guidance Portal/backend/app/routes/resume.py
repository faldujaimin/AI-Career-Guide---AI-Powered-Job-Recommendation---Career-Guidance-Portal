import os
import uuid
from typing import Optional, Dict, Any, List
from pydantic import BaseModel
from fastapi import APIRouter, Depends, UploadFile, File, HTTPException
from sqlalchemy.orm import Session

from backend.app.config import settings
from backend.app.database import get_db
from backend.app.models import User, Resume, Profile, Job, UserSkill
from backend.app.services.auth_service import get_optional_user, get_current_user
from backend.app.services.parser_service import parse_resume_content
from backend.app.routes.jobs import format_job_dict
from ml.ats_scorer import analyze_resume_ats
from ml.recommender import evaluate_job_match
from ml.taxonomy import normalize_skill

router = APIRouter(prefix="/api/resume", tags=["Resume Analyzer"])

class SyncSkillsPayload(BaseModel):
    skills: Optional[List[str]] = None

def recommend_jobs_for_resume(parsed_info: dict, target_role: str, db: Session) -> List[dict]:
    """
    Evaluates all active jobs against the parsed resume profile and returns top matching job recommendations.
    """
    user_dict = {
        "full_name": "Applicant",
        "skills": parsed_info.get("skills", []),
        "degree": parsed_info.get("degree", "B.Tech Computer Engineering"),
        "branch": parsed_info.get("branch", "Computer Science"),
        "experience_level": parsed_info.get("experience_level", "Fresher"),
        "projects": [{"title": p, "technologies": []} for p in parsed_info.get("extracted_projects", [])],
        "interests": [],
        "target_role": target_role,
        "bio": ""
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
        
    recommendations.sort(key=lambda x: x["overall_match"], reverse=True)
    return recommendations[:10]


@router.post("/upload")
async def upload_resume(
    file: UploadFile = File(...),
    current_user: Optional[User] = Depends(get_optional_user),
    db: Session = Depends(get_db)
):
    ext = os.path.splitext(file.filename)[1].lower()
    if ext not in [".pdf", ".docx", ".doc", ".txt"]:
        raise HTTPException(status_code=400, detail="Only PDF, DOCX, and TXT files are supported.")
        
    unique_filename = f"{uuid.uuid4()}_{file.filename}"
    file_path = os.path.join(settings.UPLOAD_DIR, unique_filename)
    
    content = await file.read()
    with open(file_path, "wb") as f:
        f.write(content)
        
    # Extract text & parsed profile info
    parsed_info = parse_resume_content(file_path)
    
    target_role = "Software Developer"
    if current_user:
        profile = db.query(Profile).filter(Profile.user_id == current_user.id).first()
        if profile and profile.target_role:
            target_role = profile.target_role

        # Save resume record
        db_resume = Resume(
            user_id=current_user.id,
            filename=file.filename,
            file_path=file_path,
            ats_score=0.0
        )
        db.add(db_resume)
        db.commit()

    ats_results = analyze_resume_ats(parsed_info["raw_text"], target_role)
    if current_user and 'db_resume' in locals():
        db_resume.ats_score = ats_results["ats_score"]
        db.commit()

    # Generate job recommendations for this parsed resume
    rec_jobs = recommend_jobs_for_resume(parsed_info, target_role, db)
    
    return {
        "message": "Resume analyzed successfully!",
        "filename": file.filename,
        "parsed_profile": parsed_info,
        "ats_analysis": ats_results,
        "recommended_jobs": rec_jobs
    }


@router.get("/latest")
def get_latest_resume_analysis(
    current_user: Optional[User] = Depends(get_optional_user),
    db: Session = Depends(get_db)
):
    target_role = "Software Developer"
    if current_user:
        profile = db.query(Profile).filter(Profile.user_id == current_user.id).first()
        if profile and profile.target_role:
            target_role = profile.target_role
    
    resume = None
    if current_user:
        resume = db.query(Resume).filter(Resume.user_id == current_user.id).order_by(Resume.uploaded_at.desc()).first()

    if not resume:
        user_skills = [s.skill_name for s in current_user.skills] if current_user and current_user.skills else ["Python", "SQL", "Git", "React", "FastAPI"]
        parsed_info = {
            "raw_text": f"Skills: {', '.join(user_skills)}. Degree: B.Tech Computer Engineering. Experience: 1 year.",
            "skills": user_skills,
            "degree": "B.Tech Computer Engineering",
            "branch": "Computer Science",
            "experience_level": "Fresher (0-1 yrs exp)",
            "extracted_projects": ["AI Job Recommendation Portal", "Smart Resume Scanner"]
        }
        ats_results = analyze_resume_ats(parsed_info["raw_text"], target_role)
        rec_jobs = recommend_jobs_for_resume(parsed_info, target_role, db)
        return {
            "has_uploaded": False,
            "parsed_profile": parsed_info,
            "ats_analysis": ats_results,
            "recommended_jobs": rec_jobs
        }
        
    parsed_info = parse_resume_content(resume.file_path)
    ats_results = analyze_resume_ats(parsed_info["raw_text"], target_role)
    rec_jobs = recommend_jobs_for_resume(parsed_info, target_role, db)
    
    return {
        "has_uploaded": True,
        "filename": resume.filename,
        "uploaded_at": resume.uploaded_at.isoformat(),
        "parsed_profile": parsed_info,
        "ats_analysis": ats_results,
        "recommended_jobs": rec_jobs
    }


@router.post("/sync-skills")
def sync_resume_skills_to_profile(
    payload: Optional[SyncSkillsPayload] = None,
    current_user: Optional[User] = Depends(get_optional_user),
    db: Session = Depends(get_db)
):
    if not current_user:
        raise HTTPException(
            status_code=401, 
            detail="Please sign in or log in to sync CV skills to your profile."
        )

    parsed_skills = []
    if payload and payload.skills:
        parsed_skills = payload.skills
    else:
        resume = db.query(Resume).filter(Resume.user_id == current_user.id).order_by(Resume.uploaded_at.desc()).first()
        if resume:
            parsed_info = parse_resume_content(resume.file_path)
            parsed_skills = parsed_info.get("skills", [])

    if not parsed_skills:
        parsed_skills = ["Python", "SQL", "Git", "React", "FastAPI"]

    existing_skills = {s.skill_name.lower() for s in current_user.skills}
    added_skills = []
    
    for sk in parsed_skills:
        norm_sk = normalize_skill(sk)
        if norm_sk.lower() not in existing_skills:
            db.add(UserSkill(user_id=current_user.id, skill_name=norm_sk, proficiency="Intermediate"))
            existing_skills.add(norm_sk.lower())
            added_skills.append(norm_sk)
            
    db.commit()
    return {
        "message": f"Successfully synced {len(added_skills)} skills to your career profile!",
        "added_skills": added_skills,
        "total_skills_count": len(current_user.skills)
    }
