from fastapi import APIRouter, Depends, Query, HTTPException
from sqlalchemy.orm import Session
from typing import Dict, Any, List, Optional
from pydantic import BaseModel

from backend.app.database import get_db
from backend.app.models import User, Profile, UserSkill, UserSkillProgress, Skill
from backend.app.services.auth_service import get_optional_user, get_current_user
from backend.app.services.ai_service import generate_grok_skill_map_guidance
from ml.skill_map import generate_personalized_skill_map, analyze_career_switching, ROLE_DEPENDENCY_TREES
from ml.taxonomy import normalize_skill

router = APIRouter(prefix="/api/skills", tags=["AI Skill Map"])

class ProgressUpdate(BaseModel):
    skill_name: str
    status: str  # mastered, learning, needs_improvement, missing, optional
    progress_level: Optional[str] = "learning"

DEFAULT_GUEST_SKILLS = ["Python", "SQL", "Git", "HTML", "CSS", "JavaScript"]

@router.get("/map")
def get_ai_skill_map(
    target_role: Optional[str] = None,
    current_user: Optional[User] = Depends(get_optional_user),
    db: Session = Depends(get_db)
):
    user_id = current_user.id if current_user else 0
    if current_user:
        profile = db.query(Profile).filter(Profile.user_id == current_user.id).first()
        selected_role = target_role or (profile.target_role if profile and profile.target_role else "Software Developer")
        user_skills = [s.skill_name for s in current_user.skills]
    else:
        selected_role = target_role or "Software Developer"
        user_skills = DEFAULT_GUEST_SKILLS

    if not user_skills:
        user_skills = DEFAULT_GUEST_SKILLS

    # Generate structured Skill Map graph
    map_data = generate_personalized_skill_map(user_id, selected_role, user_skills, db)
    
    # Construct Grok AI payload
    mastered = [n["name"] for n in map_data["nodes"] if n["status"] == "mastered"]
    grok_payload = {
        "target_role": selected_role,
        "mastered_skills": mastered,
        "priority_learning_skills": map_data["priority_learning_skills"]
    }
    
    grok_advice = generate_grok_skill_map_guidance(grok_payload)
    
    return {
        "user_skills": user_skills,
        "grok_advice": grok_advice,
        **map_data
    }

@router.get("/roadmap")
def get_career_roadmap(
    target_role: Optional[str] = None,
    current_user: Optional[User] = Depends(get_optional_user),
    db: Session = Depends(get_db)
):
    if current_user:
        profile = db.query(Profile).filter(Profile.user_id == current_user.id).first()
        selected_role = target_role or (profile.target_role if profile and profile.target_role else "Software Developer")
        user_skills = [s.skill_name for s in current_user.skills]
    else:
        selected_role = target_role or "Software Developer"
        user_skills = DEFAULT_GUEST_SKILLS

    if not user_skills:
        user_skills = DEFAULT_GUEST_SKILLS

    user_skill_set = {normalize_skill(s) for s in user_skills}

    tree = ROLE_DEPENDENCY_TREES.get(selected_role, ROLE_DEPENDENCY_TREES["Software Developer"])

    # Group skills into 3 progressive stages: Beginner, Intermediate, Advanced
    stages_data = {
        "Stage 1: Core Fundamentals": [],
        "Stage 2: Applied Engineering & Frameworks": [],
        "Stage 3: Advanced Architecture & Production": []
    }

    for item in tree:
        diff = item["difficulty"]
        if diff == "Beginner":
            stages_data["Stage 1: Core Fundamentals"].append(item)
        elif diff == "Intermediate":
            stages_data["Stage 2: Applied Engineering & Frameworks"].append(item)
        else:
            stages_data["Stage 3: Advanced Architecture & Production"].append(item)

    stages_result = []
    stage_idx = 1
    total_skills_count = len(tree)
    completed_total = 0

    for title, items in stages_data.items():
        if not items:
            continue
        all_sk_names = [it["name"] for it in items]
        done_sk_names = [it["name"] for it in items if normalize_skill(it["name"]) in user_skill_set or it["name"] in user_skill_set]
        completed_total += len(done_sk_names)

        stg_status = "Completed" if len(done_sk_names) == len(all_sk_names) else ("In Progress" if len(done_sk_names) > 0 or stage_idx == 1 else "Locked")

        topics = [f"{it['name']} ({it['why']})" for it in items]

        stages_result.append({
            "stage": stage_idx,
            "title": title,
            "status": stg_status,
            "skills": all_sk_names,
            "completed_skills": done_sk_names,
            "topics": topics
        })
        stage_idx += 1

    overall_progress = round((completed_total / total_skills_count) * 100.0, 1) if total_skills_count > 0 else 0.0

    return {
        "target_role": selected_role,
        "overall_progress": overall_progress,
        "user_skills": user_skills,
        "stages": stages_result
    }

@router.put("/progress")
def update_skill_progress(
    data: ProgressUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    norm_name = normalize_skill(data.skill_name)
    
    if data.status == "mastered":
        existing = db.query(UserSkill).filter(UserSkill.user_id == current_user.id, UserSkill.skill_name == norm_name).first()
        if not existing:
            db.add(UserSkill(user_id=current_user.id, skill_name=norm_name, proficiency="Intermediate"))
    else:
        db.query(UserSkill).filter(UserSkill.user_id == current_user.id, UserSkill.skill_name == norm_name).delete()
        
    db.commit()
    return {"message": f"Updated skill progress for {norm_name} to {data.status}"}

@router.get("/switching")
def get_career_switching_analysis(
    current_role: Optional[str] = "Software Developer",
    target_role: Optional[str] = "Machine Learning Engineer",
    current_user: Optional[User] = Depends(get_optional_user),
    db: Session = Depends(get_db)
):
    user_skills = [s.skill_name for s in current_user.skills] if current_user else DEFAULT_GUEST_SKILLS
    switching_data = analyze_career_switching(user_skills, current_role, target_role, db)
    return switching_data

@router.get("/multi-paths")
def get_multi_career_paths(
    current_user: Optional[User] = Depends(get_optional_user),
    db: Session = Depends(get_db)
):
    user_id = current_user.id if current_user else 0
    user_skills = [s.skill_name for s in current_user.skills] if current_user else DEFAULT_GUEST_SKILLS
    roles = ["Software Developer", "Backend Developer", "Machine Learning Engineer", "Frontend Developer", "Data Scientist"]
    
    results = []
    for r in roles:
        map_data = generate_personalized_skill_map(user_id, r, user_skills, db)
        results.append({
            "target_role": r,
            "compatibility_percentage": map_data["overall_progress_percentage"],
            "mastered_skills_count": map_data["mastered_skills_count"],
            "missing_skills_count": map_data["missing_skills_count"],
            "priority_skills": map_data["priority_learning_skills"]
        })
        
    return results
