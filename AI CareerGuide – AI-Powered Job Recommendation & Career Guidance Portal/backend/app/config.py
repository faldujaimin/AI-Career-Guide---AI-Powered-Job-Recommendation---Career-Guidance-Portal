import os
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = "AI CareerGuide API"
    SECRET_KEY: str = os.getenv("SECRET_KEY", "super-secret-key-ai-careerguide-2026-production")
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24 * 7  # 7 days
    XAI_API_KEY: str = os.getenv("XAI_API_KEY", "xai-hlvWI13SfW2JdDeQXSZjbdcKyp9juXiiFNcP4a7m65IU4CbqFIlRjHjCiUQ7zyiOU4mXXsPXGndhHZIB")
    
    # Database configuration (SQLite by default, easily swapped with PostgreSQL URI)
    DATABASE_URL: str = os.getenv("DATABASE_URL", "sqlite:///./database.db")
    
    UPLOAD_DIR: str = os.path.join(os.getcwd(), "uploads")

settings = Settings()
os.makedirs(settings.UPLOAD_DIR, exist_ok=True)
