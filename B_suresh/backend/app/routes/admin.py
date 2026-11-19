from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Dict, Any
from backend.app.database import get_db
from backend.app.models import User, Job, Company, Profile, Application
from backend.app.schemas import JobCreate, JobOut
from backend.app.services.auth_service import get_current_user

router = APIRouter(prefix="/api/admin", tags=["Admin Portal"])

def verify_admin(current_user: User = Depends(get_current_user)):
    if current_user.role != "admin":
        raise HTTPException(status_code=403, detail="Admin access required")
    return current_user

@router.get("/stats")
def get_admin_stats(admin: User = Depends(verify_admin), db: Session = Depends(get_db)):
    total_users = db.query(User).count()
    total_jobs = db.query(Job).count()
    total_applications = db.query(Application).count()
    total_companies = db.query(Company).count()
    
    return {
        "total_users": total_users,
        "total_jobs": total_jobs,
        "total_applications": total_applications,
        "total_companies": total_companies
    }

@router.post("/jobs")
def create_job_as_admin(job_data: JobCreate, admin: User = Depends(verify_admin), db: Session = Depends(get_db)):
    comp = db.query(Company).filter(Company.name == job_data.company_name).first()
    if not comp:
        comp = Company(name=job_data.company_name, location=job_data.location)
        db.add(comp)
        db.commit()
        db.refresh(comp)
        
    req_skills_str = ", ".join(job_data.required_skills)
    pref_skills_str = ", ".join(job_data.preferred_skills or [])
    
    new_job = Job(
        company_id=comp.id,
        title=job_data.title,
        category=job_data.category or "Software Development",
        location=job_data.location,
        work_mode=job_data.work_mode or "Remote",
        salary_min=job_data.salary_min or 0,
        salary_max=job_data.salary_max or 0,
        min_experience=job_data.min_experience or 0.0,
        degree_req=job_data.degree_req or "B.Tech",
        job_desc=job_data.job_desc,
        required_skills=req_skills_str,
        preferred_skills=pref_skills_str,
        deadline=job_data.deadline
    )
    db.add(new_job)
    db.commit()
    db.refresh(new_job)
    return {"message": "Job created successfully", "job_id": new_job.id}

@router.delete("/jobs/{job_id}")
def delete_job_as_admin(job_id: int, admin: User = Depends(verify_admin), db: Session = Depends(get_db)):
    job = db.query(Job).filter(Job.id == job_id).first()
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    db.delete(job)
    db.commit()
    return {"message": "Job deleted successfully"}
