from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from backend.app.database import get_db
from backend.app.models import User, Profile
from backend.app.schemas import UserRegister, UserLogin, Token, UserOut
from backend.app.services.auth_service import hash_password, verify_password, create_access_token, get_current_user

router = APIRouter(prefix="/api/auth", tags=["Auth"])

@router.post("/register", response_model=Token)
def register_user(user_data: UserRegister, db: Session = Depends(get_db)):
    db_user = db.query(User).filter(User.email == user_data.email.lower()).first()
    if db_user:
        raise HTTPException(status_code=400, detail="Email already registered")
        
    hashed_pwd = hash_password(user_data.password)
    new_user = User(
        email=user_data.email.lower(),
        password_hash=hashed_pwd,
        full_name=user_data.full_name,
        user_type=user_data.user_type or "Fresher",
        role="admin" if "admin" in user_data.email.lower() else "user"
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    
    # Create associated empty career profile
    new_profile = Profile(
        user_id=new_user.id,
        experience_level=new_user.user_type,
        target_role="Software Developer",
        degree="B.Tech Computer Engineering",
        branch="Computer Science"
    )
    db.add(new_profile)
    db.commit()
    
    access_token = create_access_token(data={"sub": new_user.id})
    return {
        "access_token": access_token,
        "token_type": "bearer",
        "user": {
            "id": new_user.id,
            "email": new_user.email,
            "full_name": new_user.full_name,
            "role": new_user.role,
            "user_type": new_user.user_type
        }
    }

@router.post("/login", response_model=Token)
def login_user(user_data: UserLogin, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == user_data.email.lower()).first()
    if not user or not verify_password(user_data.password, user.password_hash):
        raise HTTPException(status_code=400, detail="Invalid email or password")
        
    access_token = create_access_token(data={"sub": user.id})
    return {
        "access_token": access_token,
        "token_type": "bearer",
        "user": {
            "id": user.id,
            "email": user.email,
            "full_name": user.full_name,
            "role": user.role,
            "user_type": user.user_type
        }
    }

@router.get("/me", response_model=UserOut)
def get_me(current_user: User = Depends(get_current_user)):
    return current_user
