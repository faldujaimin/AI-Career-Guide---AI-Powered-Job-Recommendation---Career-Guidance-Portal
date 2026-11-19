from sqlalchemy import Column, Integer, String, Text, Float, Boolean, DateTime, ForeignKey, Table
from sqlalchemy.orm import relationship
from datetime import datetime
from backend.app.database import Base

class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String(255), unique=True, index=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    full_name = Column(String(255), nullable=False)
    role = Column(String(50), default="user")  # "user" or "admin"
    user_type = Column(String(50), default="Fresher")  # Student, Fresher, Experienced
    created_at = Column(DateTime, default=datetime.utcnow)
    
    profile = relationship("Profile", back_populates="user", uselist=False, cascade="all, delete-orphan")
    skills = relationship("UserSkill", back_populates="user", cascade="all, delete-orphan")
    skill_progress = relationship("UserSkillProgress", back_populates="user", cascade="all, delete-orphan")
    projects = relationship("Project", back_populates="user", cascade="all, delete-orphan")
    experiences = relationship("Experience", back_populates="user", cascade="all, delete-orphan")
    resumes = relationship("Resume", back_populates="user", cascade="all, delete-orphan")
    saved_jobs = relationship("SavedJob", back_populates="user", cascade="all, delete-orphan")
    applications = relationship("Application", back_populates="user", cascade="all, delete-orphan")
    job_alerts = relationship("JobAlert", back_populates="user", cascade="all, delete-orphan")
    job_reports = relationship("JobReport", back_populates="user", cascade="all, delete-orphan")

class Profile(Base):
    __tablename__ = "profiles"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), unique=True, nullable=False)
    phone = Column(String(50), nullable=True)
    location = Column(String(255), nullable=True)
    degree = Column(String(100), nullable=True)
    branch = Column(String(100), nullable=True)
    university = Column(String(255), nullable=True)
    grad_year = Column(Integer, nullable=True)
    cgpa = Column(String(50), nullable=True)
    experience_level = Column(String(50), default="Fresher")
    target_role = Column(String(100), default="Software Developer")
    interests = Column(Text, nullable=True)  # JSON or comma-separated string
    bio = Column(Text, nullable=True)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    user = relationship("User", back_populates="profile")

class SkillCategory(Base):
    __tablename__ = "skill_categories"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), unique=True, nullable=False)
    description = Column(Text, nullable=True)

class Skill(Base):
    __tablename__ = "skills"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), unique=True, index=True, nullable=False)
    category_id = Column(Integer, ForeignKey("skill_categories.id"), nullable=True)
    category = Column(String(100), nullable=False, default="General")
    difficulty = Column(String(50), default="Beginner")  # Beginner, Intermediate, Advanced, Expert
    description = Column(Text, nullable=True)
    why_learn = Column(Text, nullable=True)
    learning_resources = Column(Text, nullable=True)  # JSON string of links/tutorials
    estimated_hours = Column(Integer, default=20)

class SkillPrerequisite(Base):
    __tablename__ = "skill_prerequisites"
    
    id = Column(Integer, primary_key=True, index=True)
    skill_id = Column(Integer, ForeignKey("skills.id"), nullable=False)
    prerequisite_id = Column(Integer, ForeignKey("skills.id"), nullable=False)

class SkillDependency(Base):
    __tablename__ = "skill_dependencies"
    
    id = Column(Integer, primary_key=True, index=True)
    skill_id = Column(Integer, ForeignKey("skills.id"), nullable=False)
    parent_skill_id = Column(Integer, ForeignKey("skills.id"), nullable=False)

class UserSkill(Base):
    __tablename__ = "user_skills"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    skill_name = Column(String(100), nullable=False)
    proficiency = Column(String(50), default="Intermediate")  # Beginner, Intermediate, Advanced
    
    user = relationship("User", back_populates="skills")

class UserSkillProgress(Base):
    __tablename__ = "user_skill_progress"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    skill_id = Column(Integer, ForeignKey("skills.id"), nullable=False)
    status = Column(String(50), default="missing")  # mastered, learning, needs_improvement, missing, optional
    progress_level = Column(String(50), default="not_started")
    confidence_score = Column(Float, default=0.5)
    evidence_source = Column(String(100), default="user_rating")
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    user = relationship("User", back_populates="skill_progress")

class Project(Base):
    __tablename__ = "projects"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    title = Column(String(255), nullable=False)
    description = Column(Text, nullable=False)
    technologies = Column(String(255), nullable=False)  # Comma separated
    project_url = Column(String(255), nullable=True)
    github_url = Column(String(255), nullable=True)
    
    user = relationship("User", back_populates="projects")

class Experience(Base):
    __tablename__ = "experiences"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    job_title = Column(String(255), nullable=False)
    company = Column(String(255), nullable=False)
    duration = Column(String(100), nullable=False)
    description = Column(Text, nullable=True)
    exp_type = Column(String(50), default="Job")  # Internship or Job
    
    user = relationship("User", back_populates="experiences")

class Resume(Base):
    __tablename__ = "resumes"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    filename = Column(String(255), nullable=False)
    file_path = Column(String(500), nullable=False)
    parsed_json = Column(Text, nullable=True)  # Extracted profile JSON
    ats_score = Column(Float, default=70.0)
    uploaded_at = Column(DateTime, default=datetime.utcnow)
    
    user = relationship("User", back_populates="resumes")

# ─────────────────────────────────────────────────────────
# COMPANY MODEL – Enhanced for Marketplace
# ─────────────────────────────────────────────────────────
class Company(Base):
    __tablename__ = "companies"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False, index=True)
    description = Column(Text, nullable=True)
    industry = Column(String(100), nullable=True, default="Technology")
    size = Column(String(50), nullable=True, default="50-200")  # e.g. "10-50", "500+"
    location = Column(String(255), nullable=True)
    website = Column(String(255), nullable=True)
    logo_url = Column(String(500), nullable=True)
    is_verified = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    jobs = relationship("Job", back_populates="company", cascade="all, delete-orphan")

# ─────────────────────────────────────────────────────────
# JOB MODEL – Enhanced for Marketplace
# ─────────────────────────────────────────────────────────
class Job(Base):
    __tablename__ = "jobs"
    
    id = Column(Integer, primary_key=True, index=True)
    company_id = Column(Integer, ForeignKey("companies.id"), nullable=False)
    
    # Core Fields
    title = Column(String(255), index=True, nullable=False)
    category = Column(String(100), default="Software Development")
    job_type = Column(String(50), default="Full Time")   # Full Time, Part Time, Internship, Contract
    
    # Location & Mode
    location = Column(String(255), nullable=False)
    city = Column(String(100), nullable=True)
    state = Column(String(100), nullable=True)
    country = Column(String(100), nullable=True, default="India")
    work_mode = Column(String(50), default="Hybrid")     # Remote, Hybrid, On-site
    
    # Compensation
    salary_min = Column(Integer, default=0)
    salary_max = Column(Integer, default=0)
    currency = Column(String(10), default="INR")
    
    # Requirements
    min_experience = Column(Float, default=0.0)
    max_experience = Column(Float, default=2.0)
    degree_req = Column(String(100), default="B.Tech")
    required_skills = Column(Text, nullable=False)        # Comma separated
    preferred_skills = Column(Text, nullable=True)         # Comma separated
    
    # Content
    job_desc = Column(Text, nullable=False)
    responsibilities = Column(Text, nullable=True)         # Newline separated bullet points
    qualifications = Column(Text, nullable=True)
    benefits = Column(Text, nullable=True)
    
    # Application
    application_url = Column(String(500), nullable=True)   # External application URL
    application_source = Column(String(100), nullable=True, default="platform")
    source_type = Column(String(50), default="admin")      # admin, company, api, dataset
    
    # Status & Dates
    status = Column(String(50), default="Active")          # Active, Expired, Closed, Draft
    is_verified = Column(Boolean, default=True)
    view_count = Column(Integer, default=0)
    posted_at = Column(DateTime, default=datetime.utcnow)
    deadline = Column(String(100), nullable=True)
    
    company = relationship("Company", back_populates="jobs")

# ─────────────────────────────────────────────────────────
# CAREER ROLE MODEL
# ─────────────────────────────────────────────────────────
class CareerRole(Base):
    __tablename__ = "career_roles"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), unique=True, index=True, nullable=False)
    category = Column(String(100), nullable=False)
    description = Column(Text, nullable=False)
    avg_salary = Column(String(100), nullable=False)
    demand_level = Column(String(50), default="High")
    required_skills = Column(Text, nullable=False)
    common_technologies = Column(Text, nullable=False)
    typical_responsibilities = Column(Text, nullable=False)
    suggested_projects = Column(Text, nullable=False)

# ─────────────────────────────────────────────────────────
# SAVED JOB
# ─────────────────────────────────────────────────────────
class SavedJob(Base):
    __tablename__ = "saved_jobs"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    job_id = Column(Integer, ForeignKey("jobs.id"), nullable=False)
    saved_at = Column(DateTime, default=datetime.utcnow)
    
    user = relationship("User", back_populates="saved_jobs")
    job = relationship("Job")

# ─────────────────────────────────────────────────────────
# APPLICATION – Enhanced Tracker
# ─────────────────────────────────────────────────────────
class Application(Base):
    __tablename__ = "applications"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    job_id = Column(Integer, ForeignKey("jobs.id"), nullable=False)
    status = Column(String(50), default="Applied")  # Saved, Applied, Assessment, Interview, Offer, Rejected, Withdrawn
    cover_letter = Column(Text, nullable=True)
    resume_used = Column(String(255), nullable=True)
    next_step = Column(String(255), nullable=True)
    notes = Column(Text, nullable=True)
    applied_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    user = relationship("User", back_populates="applications")
    job = relationship("Job")

# ─────────────────────────────────────────────────────────
# JOB REPORT
# ─────────────────────────────────────────────────────────
class JobReport(Base):
    __tablename__ = "job_reports"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    job_id = Column(Integer, ForeignKey("jobs.id"), nullable=False)
    reason = Column(String(100), nullable=False)  # Incorrect info, Expired, Duplicate, Suspicious, Other
    details = Column(Text, nullable=True)
    reported_at = Column(DateTime, default=datetime.utcnow)
    reviewed = Column(Boolean, default=False)
    
    user = relationship("User", back_populates="job_reports")

# ─────────────────────────────────────────────────────────
# JOB ALERT
# ─────────────────────────────────────────────────────────
class JobAlert(Base):
    __tablename__ = "job_alerts"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    keywords = Column(String(255), nullable=False)
    location = Column(String(100), nullable=True)
    job_type = Column(String(50), nullable=True)
    work_mode = Column(String(50), nullable=True)
    min_salary = Column(Integer, nullable=True)
    frequency = Column(String(20), default="Daily")  # Daily, Weekly
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    user = relationship("User", back_populates="job_alerts")

# ─────────────────────────────────────────────────────────
# INTERVIEW QUESTION
# ─────────────────────────────────────────────────────────
class InterviewQuestion(Base):
    __tablename__ = "interview_questions"
    
    id = Column(Integer, primary_key=True, index=True)
    target_role = Column(String(100), index=True, nullable=False)
    category = Column(String(50), nullable=False)  # Technical, Role-specific, HR
    question = Column(Text, nullable=False)
    sample_answer = Column(Text, nullable=False)
    key_points = Column(Text, nullable=True)

# ─────────────────────────────────────────────────────────
# CHAT MESSAGE
# ─────────────────────────────────────────────────────────
class ChatMessage(Base):
    __tablename__ = "chat_messages"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    sender = Column(String(20), nullable=False)  # "user" or "ai"
    message = Column(Text, nullable=False)
    timestamp = Column(DateTime, default=datetime.utcnow)
