"""
Enhanced Jobs API – AI-Powered Job Opportunity Marketplace
Full CRUD, search, filter, sort, save, apply, report, company pages, admin stats.
"""
import json
from datetime import datetime
from fastapi import APIRouter, Depends, Query, HTTPException, Body
from sqlalchemy.orm import Session
from sqlalchemy import or_, and_
from typing import List, Optional, Dict, Any
from backend.app.database import get_db
from backend.app.models import (
    Job, Company, SavedJob, Application, User, Profile,
    UserSkill, Project, JobReport
)
from backend.app.services.auth_service import get_current_user, get_optional_user
from ml.recommender import evaluate_job_match

router = APIRouter(prefix="/api/jobs", tags=["Jobs Marketplace"])

# ─────────────────────────────────────────────────────────────
# HELPER: Build full job dict
# ─────────────────────────────────────────────────────────────
def format_job_dict(job: Job, db: Session, include_company: bool = True) -> Dict[str, Any]:
    comp = None
    if include_company:
        comp = db.query(Company).filter(Company.id == job.company_id).first()
    
    req_list = [s.strip() for s in job.required_skills.split(",") if s.strip()]
    pref_list = [s.strip() for s in job.preferred_skills.split(",") if s.strip()] if job.preferred_skills else []
    resp_list = [r.strip() for r in job.responsibilities.split("\n") if r.strip()] if job.responsibilities else []
    ben_list  = [b.strip() for b in job.benefits.split("\n") if b.strip()] if job.benefits else []

    return {
        "id": job.id,
        "title": job.title,
        "company_id": job.company_id,
        "company_name": comp.name if comp else "Company",
        "company_logo": comp.logo_url if comp else None,
        "company_industry": comp.industry if comp else "Technology",
        "company_verified": comp.is_verified if comp else False,
        "company_size": comp.size if comp else "",
        "category": job.category,
        "job_type": job.job_type or "Full Time",
        "location": job.location,
        "city": job.city or "",
        "state": job.state or "",
        "country": job.country or "India",
        "work_mode": job.work_mode,
        "salary_min": job.salary_min,
        "salary_max": job.salary_max,
        "currency": job.currency or "INR",
        "min_experience": job.min_experience,
        "max_experience": job.max_experience or 2.0,
        "degree_req": job.degree_req,
        "job_desc": job.job_desc,
        "responsibilities": resp_list,
        "qualifications": job.qualifications or "",
        "benefits": ben_list,
        "required_skills": req_list,
        "preferred_skills": pref_list,
        "application_url": job.application_url or "",
        "source_type": job.source_type or "admin",
        "status": job.status or "Active",
        "is_verified": job.is_verified,
        "view_count": job.view_count or 0,
        "posted_at": job.posted_at.isoformat() if job.posted_at else "",
        "deadline": job.deadline or "",
    }

def build_user_dict(current_user: User, db: Session) -> Dict[str, Any]:
    profile = db.query(Profile).filter(Profile.user_id == current_user.id).first()
    if not profile:
        profile = Profile(user_id=current_user.id)
    skills = [s.skill_name for s in current_user.skills]
    projects = [
        {"title": p.title, "technologies": p.technologies.split(",") if p.technologies else []}
        for p in current_user.projects
    ]
    interests = []
    if profile.interests:
        try:
            interests = json.loads(profile.interests)
        except Exception:
            interests = [i.strip() for i in profile.interests.split(",") if i.strip()]
    return {
        "full_name": current_user.full_name,
        "skills": skills,
        "degree": profile.degree or "B.Tech",
        "branch": profile.branch or "Computer Science",
        "experience_level": profile.experience_level or "Fresher",
        "projects": projects,
        "interests": interests,
        "target_role": profile.target_role or "Software Developer",
        "bio": profile.bio or "",
    }

# ─────────────────────────────────────────────────────────────
# GET /api/jobs  – Browse with full filters + sort
# ─────────────────────────────────────────────────────────────
@router.get("")
def get_jobs(
    search: Optional[str] = None,
    category: Optional[str] = None,
    location: Optional[str] = None,
    work_mode: Optional[str] = None,
    job_type: Optional[str] = None,
    min_exp: Optional[float] = None,
    max_exp: Optional[float] = None,
    min_salary: Optional[int] = None,
    max_salary: Optional[int] = None,
    skills: Optional[str] = None,         # comma-separated skill filters
    degree: Optional[str] = None,
    sort_by: Optional[str] = "newest",    # newest, salary, experience, deadline
    page: int = 1,
    limit: int = 20,
    db: Session = Depends(get_db)
):
    query = db.query(Job).filter(Job.status == "Active")

    if search:
        kw = f"%{search}%"
        query = query.filter(or_(
            Job.title.ilike(kw),
            Job.job_desc.ilike(kw),
            Job.required_skills.ilike(kw),
            Job.category.ilike(kw),
            Job.location.ilike(kw)
        ))
    if category and category != "All":
        query = query.filter(Job.category.ilike(f"%{category}%"))
    if location:
        query = query.filter(or_(
            Job.location.ilike(f"%{location}%"),
            Job.city.ilike(f"%{location}%"),
            Job.state.ilike(f"%{location}%")
        ))
    if work_mode and work_mode != "All":
        query = query.filter(Job.work_mode.ilike(f"%{work_mode}%"))
    if job_type and job_type != "All":
        query = query.filter(Job.job_type.ilike(f"%{job_type}%"))
    if min_exp is not None:
        query = query.filter(Job.min_experience >= min_exp)
    if max_exp is not None:
        query = query.filter(Job.min_experience <= max_exp)
    if min_salary is not None:
        query = query.filter(Job.salary_min >= min_salary)
    if max_salary is not None:
        query = query.filter(Job.salary_max <= max_salary)
    if skills:
        for sk in skills.split(","):
            sk = sk.strip()
            if sk:
                query = query.filter(Job.required_skills.ilike(f"%{sk}%"))
    if degree:
        query = query.filter(Job.degree_req.ilike(f"%{degree}%"))

    # Sorting
    if sort_by == "oldest":
        query = query.order_by(Job.posted_at.asc())
    elif sort_by == "salary":
        query = query.order_by(Job.salary_max.desc())
    elif sort_by == "experience":
        query = query.order_by(Job.min_experience.asc())
    else:
        query = query.order_by(Job.posted_at.desc())

    total = query.count()
    jobs = query.offset((page - 1) * limit).limit(limit).all()
    
    return {
        "total": total,
        "page": page,
        "limit": limit,
        "jobs": [format_job_dict(j, db) for j in jobs]
    }

# ─────────────────────────────────────────────────────────────
# GET /api/jobs/categories  – All distinct categories
# ─────────────────────────────────────────────────────────────
@router.get("/categories")
def get_categories(db: Session = Depends(get_db)):
    cats = db.query(Job.category).filter(Job.status == "Active").distinct().all()
    return sorted(list(set(c[0] for c in cats if c[0])))

# ─────────────────────────────────────────────────────────────
# GET /api/jobs/recommended  – Personalized ranked feed
# ─────────────────────────────────────────────────────────────
@router.get("/recommended")
def get_recommended_jobs(
    limit: int = 15,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    user_dict = build_user_dict(current_user, db)
    jobs = db.query(Job).filter(Job.status == "Active").all()
    recommendations = []
    
    for j in jobs:
        formatted = format_job_dict(j, db)
        match = evaluate_job_match(user_dict, formatted)
        recommendations.append({
            **formatted,
            "overall_match": match["overall_match"],
            "breakdown": match["breakdown"],
            "matching_skills": match["matching_skills"],
            "missing_skills": match["missing_skills"],
            "reasons": match["reasons"]
        })
    
    recommendations.sort(key=lambda x: x["overall_match"], reverse=True)
    return recommendations[:limit]

# ─────────────────────────────────────────────────────────────
# GET /api/jobs/saved  – User's saved jobs
# ─────────────────────────────────────────────────────────────
@router.get("/saved")
def get_saved_jobs(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    saved = db.query(SavedJob).filter(SavedJob.user_id == current_user.id).order_by(SavedJob.saved_at.desc()).all()
    result = []
    for sv in saved:
        job = db.query(Job).filter(Job.id == sv.job_id).first()
        if job:
            result.append({
                **format_job_dict(job, db),
                "saved_at": sv.saved_at.isoformat()
            })
    return result

# ─────────────────────────────────────────────────────────────
# GET /api/jobs/stats  – Marketplace statistics (admin)
# ─────────────────────────────────────────────────────────────
@router.get("/stats")
def get_marketplace_stats(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    total = db.query(Job).count()
    active = db.query(Job).filter(Job.status == "Active").count()
    companies = db.query(Company).count()
    apps = db.query(Application).count()
    saved = db.query(SavedJob).count()
    
    # Top skills in demand from job listings
    all_jobs = db.query(Job).filter(Job.status == "Active").all()
    skill_counts: Dict[str, int] = {}
    for j in all_jobs:
        for sk in [s.strip() for s in j.required_skills.split(",") if s.strip()]:
            skill_counts[sk] = skill_counts.get(sk, 0) + 1
    top_skills = sorted(skill_counts.items(), key=lambda x: x[1], reverse=True)[:10]
    
    return {
        "total_jobs": total,
        "active_jobs": active,
        "expired_jobs": total - active,
        "companies": companies,
        "total_applications": apps,
        "total_saved": saved,
        "top_skills_in_demand": [{"skill": s, "count": c} for s, c in top_skills]
    }

# ─────────────────────────────────────────────────────────────
# GET /api/jobs/{job_id}  – Full job detail with compatibility
# ─────────────────────────────────────────────────────────────
@router.get("/{job_id}")
def get_job_detail(
    job_id: int,
    db: Session = Depends(get_db),
    current_user: Optional[User] = Depends(get_optional_user)
):
    job = db.query(Job).filter(Job.id == job_id).first()
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    
    # Increment view count
    job.view_count = (job.view_count or 0) + 1
    db.commit()
    
    job_dict = format_job_dict(job, db)
    
    # Add AI compatibility if user is logged in
    if current_user:
        user_dict = build_user_dict(current_user, db)
        match = evaluate_job_match(user_dict, job_dict)
        job_dict["compatibility"] = {
            "overall_match": match["overall_match"],
            "breakdown": match["breakdown"],
            "matching_skills": match["matching_skills"],
            "missing_skills": match["missing_skills"],
            "reasons": match["reasons"]
        }
        # Check if saved / applied
        job_dict["is_saved"] = bool(
            db.query(SavedJob).filter(SavedJob.user_id == current_user.id, SavedJob.job_id == job_id).first()
        )
        app = db.query(Application).filter(Application.user_id == current_user.id, Application.job_id == job_id).first()
        job_dict["is_applied"] = bool(app)
        job_dict["application_status"] = app.status if app else None
    
    return job_dict

# ─────────────────────────────────────────────────────────────
# POST /api/jobs/{job_id}/save  – Toggle save
# ─────────────────────────────────────────────────────────────
@router.post("/{job_id}/save")
def toggle_save_job(
    job_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    existing = db.query(SavedJob).filter(
        SavedJob.user_id == current_user.id, SavedJob.job_id == job_id
    ).first()
    if existing:
        db.delete(existing)
        db.commit()
        return {"saved": False, "message": "Job removed from saved list"}
    db.add(SavedJob(user_id=current_user.id, job_id=job_id))
    db.commit()
    return {"saved": True, "message": "Job saved successfully"}

# ─────────────────────────────────────────────────────────────
# POST /api/jobs/{job_id}/apply  – Apply for a job
# ─────────────────────────────────────────────────────────────
@router.post("/{job_id}/apply")
def apply_for_job(
    job_id: int,
    cover_letter: Optional[str] = Body(None),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    existing = db.query(Application).filter(
        Application.user_id == current_user.id, Application.job_id == job_id
    ).first()
    if existing:
        return {"applied": True, "status": existing.status, "application_id": existing.id,
                "message": "You have already applied for this job"}
    
    app = Application(
        user_id=current_user.id,
        job_id=job_id,
        status="Applied",
        cover_letter=cover_letter or ""
    )
    db.add(app)
    db.commit()
    db.refresh(app)
    return {
        "applied": True,
        "status": "Applied",
        "application_id": app.id,
        "message": "Application submitted successfully!"
    }

# ─────────────────────────────────────────────────────────────
# POST /api/jobs/{job_id}/report  – Report a job listing
# ─────────────────────────────────────────────────────────────
@router.post("/{job_id}/report")
def report_job(
    job_id: int,
    reason: str = Body(...),
    details: Optional[str] = Body(None),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    report = JobReport(
        user_id=current_user.id,
        job_id=job_id,
        reason=reason,
        details=details or ""
    )
    db.add(report)
    db.commit()
    return {"reported": True, "message": "Thank you for your report. Our team will review it."}

# ─────────────────────────────────────────────────────────────
# POST /api/jobs/{job_id}/prepare  – AI Job Preparation Guide
# ─────────────────────────────────────────────────────────────
@router.post("/{job_id}/prepare")
def prepare_for_job(
    job_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    job = db.query(Job).filter(Job.id == job_id).first()
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    
    job_dict = format_job_dict(job, db)
    user_dict = build_user_dict(current_user, db)
    match = evaluate_job_match(user_dict, job_dict)
    missing_skills = match["missing_skills"]
    matching_skills = match["matching_skills"]
    
    from backend.app.services.ai_service import generate_job_preparation_guide
    prep = generate_job_preparation_guide(job_dict, user_dict, missing_skills)
    
    return {
        "job_title": job.title,
        "company": job_dict["company_name"],
        "overall_match": match["overall_match"],
        "matching_skills": matching_skills,
        "missing_skills": missing_skills,
        "preparation": prep
    }
