import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from backend.app.config import settings
from backend.app.database import engine, Base

# Import all models to ensure metadata registration
from backend.app.models import (
    User, Profile, Skill, UserSkill, Project, Experience, Resume,
    Company, Job, CareerRole, SavedJob, Application, InterviewQuestion, ChatMessage,
    JobReport, JobAlert
)

# Import routes
from backend.app.routes import (
    auth, profile, jobs, recommendations, skills,
    resume, career, projects, interview, chat, admin
)
from backend.app.routes import marketplace

# Create database tables automatically
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title=settings.PROJECT_NAME,
    description="AI-Powered Job Recommendation & Career Guidance Portal REST API",
    version="2.0.0"
)

# CORS Middleware setup
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include Router endpoints
app.include_router(auth.router)
app.include_router(profile.router)
app.include_router(jobs.router)
app.include_router(marketplace.router)
app.include_router(recommendations.router)
app.include_router(skills.router)
app.include_router(resume.router)
app.include_router(career.router)
app.include_router(projects.router)
app.include_router(interview.router)
app.include_router(chat.router)
app.include_router(admin.router)

# Mount upload directory for serving uploaded resume files
if os.path.exists(settings.UPLOAD_DIR):
    app.mount("/uploads", StaticFiles(directory=settings.UPLOAD_DIR), name="uploads")

@app.get("/")
def root_endpoint():
    return {
        "status": "online",
        "app_name": settings.PROJECT_NAME,
        "version": "2.0.0",
        "docs_url": "/docs"
    }
