from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List, Dict, Any
from backend.app.database import get_db
from backend.app.models import User, Profile
from backend.app.services.auth_service import get_current_user

router = APIRouter(prefix="/api/projects", tags=["Project Recommendations"])

PROJECT_CATALOG = {
    "Machine Learning Engineer": [
        {
            "id": 1,
            "title": "AI Resume & ATS Optimization Engine",
            "difficulty": "Intermediate",
            "technologies": ["Python", "Flask", "Scikit-Learn", "NLTK", "React"],
            "expected_learning": "NLP text parsing, TF-IDF vectorization, cosine similarity, REST API creation",
            "suggested_features": ["PDF/DOCX extraction", "Keyword matching", "Before/After bullet improver"],
            "portfolio_value": "High - Demonstrates practical NLP + Full-Stack deployment"
        },
        {
            "id": 2,
            "title": "Customer Churn Prediction System",
            "difficulty": "Beginner-Intermediate",
            "technologies": ["Python", "Pandas", "Scikit-Learn", "Streamlit"],
            "expected_learning": "Exploratory data analysis, feature engineering, classification algorithms (XGBoost/RandomForest)",
            "suggested_features": ["Interactive input slider UI", "SHAP feature importance plots", "Model evaluation dashboard"],
            "portfolio_value": "High - Applied business analytics & predictive modeling"
        },
        {
            "id": 3,
            "title": "Real-Time Object Detection Pipeline",
            "difficulty": "Advanced",
            "technologies": ["Python", "PyTorch", "OpenCV", "FastAPI", "Docker"],
            "expected_learning": "Convolutional Neural Networks (YOLO), computer vision, streaming frame processing",
            "suggested_features": ["Webcam video stream detection", "Bounding box labeling", "Containerized API"],
            "portfolio_value": "Very High - Deep learning computer vision & MLOps deployment"
        }
    ],
    "Software Developer": [
        {
            "id": 4,
            "title": "Full-Stack Task & Project Management System",
            "difficulty": "Intermediate",
            "technologies": ["React", "FastAPI", "PostgreSQL", "Docker", "Tailwind CSS"],
            "expected_learning": "REST API design, JWT auth, database relational schema, drag-and-drop UI state",
            "suggested_features": ["Kanban board", "User role permissions", "Email notifications", "Docker Compose setup"],
            "portfolio_value": "High - Core full-stack engineering fundamentals"
        },
        {
            "id": 5,
            "title": "Real-Time Collaborative Code Editor",
            "difficulty": "Advanced",
            "technologies": ["Node.js", "Express.js", "WebSockets", "React", "Monaco Editor"],
            "expected_learning": "WebSocket bi-directional messaging, concurrent state synchronization, code execution sandbox",
            "suggested_features": ["Multi-user cursor sync", "Syntax highlighting", "Live code runner"],
            "portfolio_value": "Very High - Complex web engineering & real-time system architecture"
        }
    ],
    "Data Scientist": [
        {
            "id": 6,
            "title": "E-Commerce Customer Segmentation & Analytics",
            "difficulty": "Intermediate",
            "technologies": ["Python", "Pandas", "Seaborn", "K-Means Clustering", "Tableau"],
            "expected_learning": "RFM analysis (Recency, Frequency, Monetary), unsupervised clustering, dashboard story",
            "suggested_features": ["Cluster profiling charts", "Targeted marketing cohort insights", "Interactive KPI dashboard"],
            "portfolio_value": "High - Clear business ROI & statistical storytelling"
        }
    ]
}

@router.get("/recommendations")
def get_recommended_projects(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    profile = db.query(Profile).filter(Profile.user_id == current_user.id).first()
    target_role = profile.target_role if profile and profile.target_role else "Software Developer"
    
    projects = PROJECT_CATALOG.get(target_role)
    if not projects:
        projects = PROJECT_CATALOG["Software Developer"]
        
    return {
        "target_role": target_role,
        "recommended_projects": projects
    }
