from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import Dict, Any, List
from backend.app.database import get_db
from backend.app.models import User, Profile, ChatMessage
from backend.app.schemas import ChatRequest, ChatResponse
from backend.app.services.auth_service import get_current_user
from backend.app.services.ai_service import generate_career_chat_response

router = APIRouter(prefix="/api/chat", tags=["AI Career Assistant"])

@router.post("", response_model=ChatResponse)
def chat_with_career_assistant(
    data: ChatRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    profile = db.query(Profile).filter(Profile.user_id == current_user.id).first()
    skills = [s.skill_name for s in current_user.skills]
    
    user_dict = {
        "full_name": current_user.full_name,
        "target_role": profile.target_role if profile and profile.target_role else "Software Developer",
        "degree": profile.degree if profile and profile.degree else "B.Tech",
        "skills": skills
    }
    
    # Save user message
    db_msg = ChatMessage(user_id=current_user.id, sender="user", message=data.message)
    db.add(db_msg)
    
    reply_text = generate_career_chat_response(data.message, user_dict)
    
    # Save AI reply
    db_ai_msg = ChatMessage(user_id=current_user.id, sender="ai", message=reply_text)
    db.add(db_ai_msg)
    db.commit()
    
    return {"reply": reply_text}

@router.get("/history")
def get_chat_history(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    msgs = db.query(ChatMessage).filter(ChatMessage.user_id == current_user.id).order_by(ChatMessage.timestamp.asc()).all()
    return [
        {
            "id": m.id,
            "sender": m.sender,
            "message": m.message,
            "timestamp": m.timestamp
        } for m in msgs
    ]
