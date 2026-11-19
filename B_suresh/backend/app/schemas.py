from pydantic import BaseModel, EmailStr
from typing import Optional, List, Dict, Any
from datetime import datetime

# Auth Schemas
class UserRegister(BaseModel):
    email: EmailStr
    password: str
    full_name: str
    user_type: Optional[str] = "Fresher"

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: Dict[str, Any]

class UserOut(BaseModel):
    id: int
    email: str
    full_name: str
    role: str
    user_type: str
    created_at: datetime
    
    class Config:
        from_attributes = True

# Profile & Sub-entities Schemas
class ProjectCreate(BaseModel):
    title: str
    description: str
    technologies: str
    project_url: Optional[str] = None
    github_url: Optional[str] = None

class ProjectOut(ProjectCreate):
    id: int
    user_id: int
    
    class Config:
        from_attributes = True

class ExperienceCreate(BaseModel):
    job_title: str
    company: str
    duration: str
    description: Optional[str] = None
    exp_type: Optional[str] = "Job"

class ExperienceOut(ExperienceCreate):
    id: int
    user_id: int
    
    class Config:
        from_attributes = True

class SkillCreate(BaseModel):
    skill_name: str
    proficiency: Optional[str] = "Intermediate"

class ProfileUpdate(BaseModel):
    phone: Optional[str] = None
    location: Optional[str] = None
    degree: Optional[str] = None
    branch: Optional[str] = None
    university: Optional[str] = None
    grad_year: Optional[int] = None
    cgpa: Optional[str] = None
    experience_level: Optional[str] = None
    target_role: Optional[str] = None
    interests: Optional[List[str]] = None
    bio: Optional[str] = None
    skills: Optional[List[str]] = None

class ProfileOut(BaseModel):
    id: int
    user_id: int
    phone: Optional[str]
    location: Optional[str]
    degree: Optional[str]
    branch: Optional[str]
    university: Optional[str]
    grad_year: Optional[int]
    cgpa: Optional[str]
    experience_level: Optional[str]
    target_role: Optional[str]
    interests: Optional[List[str]]
    bio: Optional[str]
    skills: List[str] = []
    projects: List[ProjectOut] = []
    experiences: List[ExperienceOut] = []

# Job Schemas
class JobCreate(BaseModel):
    company_name: str
    title: str
    category: Optional[str] = "Software Development"
    location: str
    work_mode: Optional[str] = "Remote"
    salary_min: Optional[int] = 0
    salary_max: Optional[int] = 0
    min_experience: Optional[float] = 0.0
    degree_req: Optional[str] = "B.Tech"
    job_desc: str
    required_skills: List[str]
    preferred_skills: Optional[List[str]] = []
    deadline: Optional[str] = None

class JobOut(BaseModel):
    id: int
    title: str
    company_name: str
    category: str
    location: str
    work_mode: str
    salary_min: int
    salary_max: int
    min_experience: float
    degree_req: str
    job_desc: str
    required_skills: List[str]
    preferred_skills: List[str]
    posted_at: datetime
    deadline: Optional[str]
    match_score: Optional[float] = None
    match_breakdown: Optional[Dict[str, Any]] = None
    
    class Config:
        from_attributes = True

# Chat & AI Schemas
class ChatRequest(BaseModel):
    message: str

class ChatResponse(BaseModel):
    reply: str

class AnswerSubmit(BaseModel):
    question_id: int
    user_answer: str

class InterviewFeedback(BaseModel):
    question_id: int
    score: float
    feedback: str
    key_improvements: List[str]
    sample_enhanced_answer: str
