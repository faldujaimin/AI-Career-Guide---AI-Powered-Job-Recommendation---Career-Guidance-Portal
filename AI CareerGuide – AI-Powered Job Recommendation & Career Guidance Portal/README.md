# AI CareerGuide – AI-Powered Job Recommendation & Career Guidance Portal

**AI CareerGuide** is an intelligent full-stack career platform designed to help students, freshers, and experienced job seekers discover suitable career paths, analyze skill gaps, optimize resumes for ATS compatibility, follow adaptive stage-by-stage learning roadmaps, practice AI mock interviews, and receive **explainable AI job recommendations**.

---

## 🌟 Key Features

1. **Explainable Multi-Factor AI Recommendation Engine**
   - Computes weighted compatibility scores (0–100%) across 6 dimensions:
     - **Technical Skill Overlap (40%)**
     - **Education Matching (15%)**
     - **Experience Level Criteria (15%)**
     - **Project Portfolio Relevance (10%)**
     - **Target Career Goal Alignment (10%)**
     - **Semantic Similarity via TF-IDF Vectorization & Cosine Distance (10%)**
   - Explicitly displays matched skills, missing skills, and human-readable reasoning cards.

2. **NLP Skill Extraction & Normalized Taxonomy**
   - Automatically normalizes skill variations (e.g. `ML` → `Machine Learning`, `Python 3` → `Python`, `React JS` → `React`).
   - Categorizes skills into Programming Languages, Frameworks, Databases, Cloud & DevOps, AI/ML, and Soft Skills.

3. **Adaptive Stage-by-Stage Career Roadmap**
   - Identifies candidate skill gaps for a target role.
   - Generates a customized 6-stage roadmap (Fundamentals → Algorithms → Frameworks → Advanced & Deployment → Projects → Interviews) starting from the candidate's current skill level.

4. **ATS Resume Analyzer & Bullet Point Optimizer**
   - Upload PDF, DOCX, or TXT resumes for text extraction and ATS keyword density evaluation.
   - Provides concrete "Before vs After" bullet point rewrites replacing weak descriptions with quantified achievements.

5. **AI Career Chatbot Assistant**
   - Context-aware counselor providing instant answers to queries like:
     - *"What jobs can I apply for?"*
     - *"What skills should I learn next for Machine Learning?"*
     - *"Am I ready for a Python Developer role?"*

6. **Interactive Features**
   - **Job Search Portal:** Search & filter by role, location, work mode, and min experience.
   - **Job Readiness Gauge:** Detailed multi-metric breakdown (Skills 30%, Projects 20%, Resume 20%, Experience 15%, Interview 15%).
   - **Career Comparison Matrix:** Compare up to 3 career paths side-by-side across salary, demand, responsibilities, and suggested projects.
   - **AI Mock Interview Simulator:** Category selection (Technical, Role-specific, HR) with real-time feedback evaluation.
   - **Project Recommendation Hub:** Curated portfolio projects complete with tech stack, difficulty, and feature checklists.
   - **Admin Management Panel:** Manage job postings, companies, users, and system analytics.

---

## 🏗 Tech Stack & Architecture

- **Backend:** Python 3.10+, FastAPI, SQLAlchemy, SQLite (production-ready for PostgreSQL), Pydantic v2, PyJWT.
- **Frontend:** React (Vite), Tailwind CSS, Lucide Icons, Recharts Analytics.
- **AI / ML:** Scikit-Learn (TF-IDF & Cosine Similarity), PyPDF / python-docx, Regex entity extraction, Normalized Skill Taxonomy dictionary engine.

---

## 🚀 Quick Setup & Execution

### 1. Prerequisites
- Python 3.10+
- Node.js v18+ & npm

### 2. Backend Setup
```bash
# Navigate to project root directory
python -m pip install -r requirements.txt

# Seed initial database with sample jobs, users, and career metadata
python seed_data.py

# Run FastAPI backend dev server
python -m uvicorn backend.app.main:app --reload --port 8000
```
Backend API interactive documentation will be available at [http://localhost:8000/docs](http://localhost:8000/docs).

### 3. Frontend Setup
```bash
# Navigate to frontend directory
cd frontend

# Install frontend dependencies
npm install

# Run Vite frontend dev server
npm run dev
```
Frontend web portal will be accessible at [http://localhost:5173](http://localhost:5173).

---

## 🔑 Demo Account Credentials

| User Role | Email | Password |
|---|---|---|
| Candidate (Fresher) | `jaimin@example.com` | `user123` |
| System Admin | `admin@aicareerguide.com` | `admin123` |

---

## 🧪 Running Unit Tests

```bash
python -m pytest tests/
```
