from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Dict, Any
from backend.app.database import get_db
from backend.app.models import User, Profile, InterviewQuestion
from backend.app.schemas import AnswerSubmit, InterviewFeedback
from backend.app.services.auth_service import get_current_user
from backend.app.services.ai_service import evaluate_interview_answer

router = APIRouter(prefix="/api/interview", tags=["Interview Prep"])

@router.get("/questions")
def get_interview_questions(category: str = "All", current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    profile = db.query(Profile).filter(Profile.user_id == current_user.id).first()
    target_role = profile.target_role if profile and profile.target_role else "Software Developer"
    
    query = db.query(InterviewQuestion).filter(
        (InterviewQuestion.target_role == target_role) | (InterviewQuestion.target_role == "General")
    )
    if category != "All":
        query = query.filter(InterviewQuestion.category == category)
        
    questions = query.all()
    return [
        {
            "id": q.id,
            "target_role": q.target_role,
            "category": q.category,
            "question": q.question,
            "sample_answer": q.sample_answer,
            "key_points": q.key_points.split(";") if q.key_points else []
        } for q in questions
    ]

@router.post("/evaluate", response_model=InterviewFeedback)
def evaluate_user_interview_answer(
    data: AnswerSubmit,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    q = db.query(InterviewQuestion).filter(InterviewQuestion.id == data.question_id).first()
    if not q:
        raise HTTPException(status_code=404, detail="Question not found")
        
    evaluation = evaluate_interview_answer(q.question, data.user_answer, q.target_role)
    return {
        "question_id": data.question_id,
        "score": evaluation["score"],
        "feedback": evaluation["feedback"],
        "key_improvements": evaluation["key_improvements"],
        "sample_enhanced_answer": evaluation["sample_enhanced_answer"]
    }
