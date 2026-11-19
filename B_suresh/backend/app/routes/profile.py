import json
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Dict, Any
from backend.app.database import get_db
from backend.app.models import User, Profile, UserSkill, Project, Experience
from backend.app.schemas import ProfileOut, ProfileUpdate, ProjectCreate, ExperienceCreate
from backend.app.services.auth_service import get_current_user
from ml.taxonomy import normalize_skill

router = APIRouter(prefix="/api/profile", tags=["Profile"])

@router.get("", response_model=Dict[str, Any])
def get_user_profile(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    profile = db.query(Profile).filter(Profile.user_id == current_user.id).first()
    if not profile:
        profile = Profile(user_id=current_user.id)
        db.add(profile)
        db.commit()
        db.refresh(profile)
        
    skills = [s.skill_name for s in current_user.skills]
    projects = [
        {
            "id": p.id,
            "title": p.title,
            "description": p.description,
            "technologies": p.technologies.split(",") if p.technologies else [],
            "project_url": p.project_url,
            "github_url": p.github_url
        } for p in current_user.projects
    ]
    experiences = [
        {
            "id": e.id,
            "job_title": e.job_title,
            "company": e.company,
            "duration": e.duration,
            "description": e.description,
            "exp_type": e.exp_type
        } for e in current_user.experiences
    ]
    
    interests_list = []
    if profile.interests:
        try:
            interests_list = json.loads(profile.interests)
        except Exception:
            interests_list = [i.strip() for i in profile.interests.split(",") if i.strip()]
            
    return {
        "id": profile.id,
        "user_id": current_user.id,
        "full_name": current_user.full_name,
        "email": current_user.email,
        "user_type": current_user.user_type,
        "phone": profile.phone,
        "location": profile.location,
        "degree": profile.degree,
        "branch": profile.branch,
        "university": profile.university,
        "grad_year": profile.grad_year,
        "cgpa": profile.cgpa,
        "experience_level": profile.experience_level,
        "target_role": profile.target_role,
        "interests": interests_list,
        "bio": profile.bio,
        "skills": skills,
        "projects": projects,
        "experiences": experiences
    }

@router.put("", response_model=Dict[str, Any])
def update_user_profile(
    data: ProfileUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    profile = db.query(Profile).filter(Profile.user_id == current_user.id).first()
    if not profile:
        profile = Profile(user_id=current_user.id)
        db.add(profile)
        
    if data.phone is not None: profile.phone = data.phone
    if data.location is not None: profile.location = data.location
    if data.degree is not None: profile.degree = data.degree
    if data.branch is not None: profile.branch = data.branch
    if data.university is not None: profile.university = data.university
    if data.grad_year is not None: profile.grad_year = data.grad_year
    if data.cgpa is not None: profile.cgpa = data.cgpa
    if data.experience_level is not None: profile.experience_level = data.experience_level
    if data.target_role is not None: profile.target_role = data.target_role
    if data.bio is not None: profile.bio = data.bio
    if data.interests is not None:
        profile.interests = json.dumps(data.interests)
        
    if data.skills is not None:
        # Clear existing skills and insert normalized skills
        db.query(UserSkill).filter(UserSkill.user_id == current_user.id).delete()
        for sk in data.skills:
            norm = normalize_skill(sk)
            db.add(UserSkill(user_id=current_user.id, skill_name=norm))
            
    db.commit()
    return get_user_profile(current_user=current_user, db=db)

@router.post("/projects")
def add_project(proj: ProjectCreate, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    new_p = Project(
        user_id=current_user.id,
        title=proj.title,
        description=proj.description,
        technologies=proj.technologies,
        project_url=proj.project_url,
        github_url=proj.github_url
    )
    db.add(new_p)
    db.commit()
    db.refresh(new_p)
    return {"message": "Project added successfully", "project_id": new_p.id}

@router.delete("/projects/{project_id}")
def delete_project(project_id: int, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    p = db.query(Project).filter(Project.id == project_id, Project.user_id == current_user.id).first()
    if not p:
        raise HTTPException(status_code=404, detail="Project not found")
    db.delete(p)
    db.commit()
    return {"message": "Project deleted successfully"}
