"""
Marketplace Router – Application Tracker, Job Alerts, Company Pages
"""
from fastapi import APIRouter, Depends, HTTPException, Body
from sqlalchemy.orm import Session
from typing import Optional, Dict, Any
from backend.app.database import get_db
from backend.app.models import Application, Job, Company, JobAlert, User, Profile
from backend.app.services.auth_service import get_current_user
from backend.app.routes.jobs import format_job_dict

router = APIRouter(prefix="/api/marketplace", tags=["Marketplace"])

# ─────────────────────────────────────────────────────────────
# GET /api/marketplace/applications  – Kanban tracker
# ─────────────────────────────────────────────────────────────
@router.get("/applications")
def get_applications(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    apps = db.query(Application).filter(
        Application.user_id == current_user.id
    ).order_by(Application.applied_at.desc()).all()
    
    result = []
    for ap in apps:
        job = db.query(Job).filter(Job.id == ap.job_id).first()
        if job:
            result.append({
                "application_id": ap.id,
                "job_id": ap.job_id,
                "job_title": job.title,
                "job_type": job.job_type,
                "work_mode": job.work_mode,
                "location": job.location,
                "company_name": format_job_dict(job, db, include_company=True)["company_name"],
                "company_logo": format_job_dict(job, db, include_company=True)["company_logo"],
                "status": ap.status,
                "cover_letter": ap.cover_letter or "",
                "next_step": ap.next_step or "",
                "notes": ap.notes or "",
                "applied_at": ap.applied_at.isoformat(),
                "updated_at": ap.updated_at.isoformat() if ap.updated_at else ap.applied_at.isoformat(),
                "salary_min": job.salary_min,
                "salary_max": job.salary_max,
                "currency": job.currency or "INR",
            })
    return result

# ─────────────────────────────────────────────────────────────
# PUT /api/marketplace/applications/{app_id}  – Update status
# ─────────────────────────────────────────────────────────────
@router.put("/applications/{app_id}")
def update_application_status(
    app_id: int,
    status: Optional[str] = Body(None),
    next_step: Optional[str] = Body(None),
    notes: Optional[str] = Body(None),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    app = db.query(Application).filter(
        Application.id == app_id, Application.user_id == current_user.id
    ).first()
    if not app:
        raise HTTPException(status_code=404, detail="Application not found")
    
    VALID_STATUSES = ["Saved", "Applied", "Assessment", "Interview", "Offer", "Rejected", "Withdrawn"]
    if status and status in VALID_STATUSES:
        app.status = status
    if next_step is not None:
        app.next_step = next_step
    if notes is not None:
        app.notes = notes
    
    db.commit()
    return {"updated": True, "status": app.status}

# ─────────────────────────────────────────────────────────────
# GET /api/marketplace/tracker/summary  – Kanban summary stats
# ─────────────────────────────────────────────────────────────
@router.get("/tracker/summary")
def get_tracker_summary(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    apps = db.query(Application).filter(Application.user_id == current_user.id).all()
    summary = {
        "total": len(apps),
        "saved": 0, "applied": 0, "assessment": 0,
        "interview": 0, "offer": 0, "rejected": 0, "withdrawn": 0
    }
    for ap in apps:
        key = ap.status.lower().replace(" ", "_")
        if key in summary:
            summary[key] += 1
    return summary

# ─────────────────────────────────────────────────────────────
# GET /api/marketplace/companies  – All companies
# ─────────────────────────────────────────────────────────────
@router.get("/companies")
def get_companies(db: Session = Depends(get_db)):
    companies = db.query(Company).all()
    result = []
    for c in companies:
        active_jobs = db.query(Job).filter(
            Job.company_id == c.id, Job.status == "Active"
        ).count()
        result.append({
            "id": c.id,
            "name": c.name,
            "description": c.description or "",
            "industry": c.industry or "Technology",
            "size": c.size or "",
            "location": c.location or "",
            "website": c.website or "",
            "logo_url": c.logo_url or "",
            "is_verified": c.is_verified,
            "active_jobs": active_jobs,
        })
    return sorted(result, key=lambda x: x["active_jobs"], reverse=True)

# ─────────────────────────────────────────────────────────────
# GET /api/marketplace/companies/{company_id}
# ─────────────────────────────────────────────────────────────
@router.get("/companies/{company_id}")
def get_company_detail(company_id: int, db: Session = Depends(get_db)):
    company = db.query(Company).filter(Company.id == company_id).first()
    if not company:
        raise HTTPException(status_code=404, detail="Company not found")
    
    jobs = db.query(Job).filter(Job.company_id == company_id, Job.status == "Active").all()
    return {
        "id": company.id,
        "name": company.name,
        "description": company.description or "",
        "industry": company.industry or "Technology",
        "size": company.size or "",
        "location": company.location or "",
        "website": company.website or "",
        "logo_url": company.logo_url or "",
        "is_verified": company.is_verified,
        "active_jobs": [format_job_dict(j, db) for j in jobs],
    }

# ─────────────────────────────────────────────────────────────
# POST /api/marketplace/alerts  – Create job alert
# ─────────────────────────────────────────────────────────────
@router.post("/alerts")
def create_job_alert(
    keywords: str = Body(...),
    location: Optional[str] = Body(None),
    job_type: Optional[str] = Body(None),
    work_mode: Optional[str] = Body(None),
    min_salary: Optional[int] = Body(None),
    frequency: str = Body("Daily"),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    alert = JobAlert(
        user_id=current_user.id,
        keywords=keywords,
        location=location,
        job_type=job_type,
        work_mode=work_mode,
        min_salary=min_salary,
        frequency=frequency
    )
    db.add(alert)
    db.commit()
    db.refresh(alert)
    return {"created": True, "alert_id": alert.id, "message": f"Alert created for '{keywords}'"}

# ─────────────────────────────────────────────────────────────
# GET /api/marketplace/alerts
# ─────────────────────────────────────────────────────────────
@router.get("/alerts")
def get_job_alerts(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    alerts = db.query(JobAlert).filter(JobAlert.user_id == current_user.id).all()
    return [
        {
            "id": a.id, "keywords": a.keywords, "location": a.location or "",
            "job_type": a.job_type or "Any", "work_mode": a.work_mode or "Any",
            "min_salary": a.min_salary, "frequency": a.frequency,
            "is_active": a.is_active, "created_at": a.created_at.isoformat()
        }
        for a in alerts
    ]

# ─────────────────────────────────────────────────────────────
# DELETE /api/marketplace/alerts/{alert_id}
# ─────────────────────────────────────────────────────────────
@router.delete("/alerts/{alert_id}")
def delete_job_alert(
    alert_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    alert = db.query(JobAlert).filter(
        JobAlert.id == alert_id, JobAlert.user_id == current_user.id
    ).first()
    if not alert:
        raise HTTPException(status_code=404, detail="Alert not found")
    db.delete(alert)
    db.commit()
    return {"deleted": True}
