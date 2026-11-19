import sqlite3
import os
import sys

db_path = "database.db"

def migrate_database():
    conn = sqlite3.connect(db_path)
    c = conn.cursor()
    
    # 1. Check & add columns to companies
    c.execute("PRAGMA table_info(companies)")
    existing_comp_cols = set(col[1] for col in c.fetchall())
    new_comp_cols = [
        ("description", "TEXT DEFAULT ''"),
        ("industry", "VARCHAR(100) DEFAULT 'Technology'"),
        ("size", "VARCHAR(50) DEFAULT '50-200'"),
        ("is_verified", "BOOLEAN DEFAULT 1"),
        ("created_at", "DATETIME DEFAULT NULL")
    ]
    for col_name, col_def in new_comp_cols:
        if col_name not in existing_comp_cols:
            print(f"Adding column {col_name} to companies")
            c.execute(f"ALTER TABLE companies ADD COLUMN {col_name} {col_def}")

    # 2. Check & add columns to jobs
    c.execute("PRAGMA table_info(jobs)")
    existing_job_cols = set(col[1] for col in c.fetchall())
    new_job_cols = [
        ("job_type", "VARCHAR(50) DEFAULT 'Full Time'"),
        ("city", "VARCHAR(100) DEFAULT 'Bengaluru'"),
        ("state", "VARCHAR(100) DEFAULT 'Karnataka'"),
        ("country", "VARCHAR(100) DEFAULT 'India'"),
        ("currency", "VARCHAR(10) DEFAULT 'INR'"),
        ("max_experience", "FLOAT DEFAULT 2.0"),
        ("responsibilities", "TEXT DEFAULT ''"),
        ("qualifications", "TEXT DEFAULT ''"),
        ("benefits", "TEXT DEFAULT ''"),
        ("application_url", "VARCHAR(500) DEFAULT ''"),
        ("application_source", "VARCHAR(100) DEFAULT 'platform'"),
        ("source_type", "VARCHAR(50) DEFAULT 'admin'"),
        ("status", "VARCHAR(50) DEFAULT 'Active'"),
        ("is_verified", "BOOLEAN DEFAULT 1"),
        ("view_count", "INTEGER DEFAULT 0")
    ]
    for col_name, col_def in new_job_cols:
        if col_name not in existing_job_cols:
            print(f"Adding column {col_name} to jobs")
            c.execute(f"ALTER TABLE jobs ADD COLUMN {col_name} {col_def}")

    # 3. Check & add columns to applications
    c.execute("PRAGMA table_info(applications)")
    existing_app_cols = set(col[1] for col in c.fetchall())
    new_app_cols = [
        ("cover_letter", "TEXT DEFAULT ''"),
        ("next_step", "VARCHAR(255) DEFAULT ''"),
        ("notes", "TEXT DEFAULT ''"),
        ("updated_at", "DATETIME DEFAULT NULL")
    ]
    for col_name, col_def in new_app_cols:
        if col_name not in existing_app_cols:
            print(f"Adding column {col_name} to applications")
            c.execute(f"ALTER TABLE applications ADD COLUMN {col_name} {col_def}")

    conn.commit()
    conn.close()
    print("Column migrations committed.")

    # 4. Create missing tables using SQLAlchemy
    sys.path.append(os.path.dirname(os.path.abspath(__file__)))
    from backend.app.database import engine, Base
    from backend.app.models import JobReport, JobAlert
    Base.metadata.create_all(bind=engine)
    print("Base.metadata.create_all successfully executed for new tables.")

if __name__ == "__main__":
    migrate_database()
