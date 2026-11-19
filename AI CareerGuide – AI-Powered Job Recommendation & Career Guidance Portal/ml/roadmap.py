"""
Adaptive Step-by-Step AI Career Roadmap Generator.
"""
from typing import Dict, Any, List
from ml.taxonomy import normalize_skill

# Predefined role roadmaps database templates
ROLE_ROADMAP_TEMPLATES = {
    "Machine Learning Engineer": [
        {
            "stage": 1,
            "title": "Programming & Data Fundamentals",
            "skills": ["Python", "SQL", "Git"],
            "topics": ["Python Data Types & Control Flow", "SQL Queries & Aggregations", "Version Control with Git"]
        },
        {
            "stage": 2,
            "title": "Data Analysis & Mathematics",
            "skills": ["NumPy", "Pandas", "Mathematics"],
            "topics": ["Data Wrangling with Pandas", "Matrix Math with NumPy", "Linear Algebra & Statistics"]
        },
        {
            "stage": 3,
            "title": "Core Machine Learning",
            "skills": ["Scikit-Learn", "Machine Learning"],
            "topics": ["Regression & Classification", "Clustering & Feature Engineering", "Model Evaluation Metrics"]
        },
        {
            "stage": 4,
            "title": "Deep Learning & Neural Networks",
            "skills": ["TensorFlow", "PyTorch", "Deep Learning"],
            "topics": ["Artificial Neural Networks", "CNNs & Computer Vision", "Transformers & Natural Language Processing"]
        },
        {
            "stage": 5,
            "title": "Deployment & MLOps",
            "skills": ["Flask", "FastAPI", "Docker", "AWS"],
            "topics": ["RESTful API Development", "Containerization with Docker", "Cloud Model Deployment"]
        },
        {
            "stage": 6,
            "title": "Portfolio & Interview Prep",
            "skills": ["Projects", "System Design"],
            "topics": ["End-to-End ML Projects", "ML System Design", "Coding & Behavioral Interviews"]
        }
    ],
    "Software Developer": [
        {
            "stage": 1,
            "title": "Programming & Logic",
            "skills": ["Python", "Java", "JavaScript", "C++"],
            "topics": ["Variables, Data Structures, OOP", "Algorithms & Problem Solving", "Git & GitHub Workflow"]
        },
        {
            "stage": 2,
            "title": "Data Structures & Algorithms",
            "skills": ["DSA", "Problem Solving"],
            "topics": ["Arrays, Linked Lists, Trees, Graphs", "Sorting & Searching", "Dynamic Programming"]
        },
        {
            "stage": 3,
            "title": "Databases & Backend Basics",
            "skills": ["SQL", "PostgreSQL", "MongoDB"],
            "topics": ["Database Design & Normalization", "Indexing & Optimization", "ORM & Query Building"]
        },
        {
            "stage": 4,
            "title": "Frameworks & System Architecture",
            "skills": ["React", "Node.js", "Express.js", "FastAPI", "Django"],
            "topics": ["RESTful APIs & Middleware", "Frontend UI Integration", "Authentication & Security"]
        },
        {
            "stage": 5,
            "title": "DevOps & Cloud Deployment",
            "skills": ["Docker", "AWS", "CI/CD"],
            "topics": ["Containerization", "Automated Testing & Pipelines", "Cloud Deployment"]
        },
        {
            "stage": 6,
            "title": "Portfolio & System Design",
            "skills": ["Projects", "System Design"],
            "topics": ["Full-Stack Portfolio App", "Scalable System Architecture", "Mock Interviews"]
        }
    ],
    "Data Scientist": [
        {
            "stage": 1,
            "title": "Programming & Database Foundations",
            "skills": ["Python", "SQL", "R"],
            "topics": ["Python Data Analytics", "Advanced SQL Window Functions", "Data Extraction"]
        },
        {
            "stage": 2,
            "title": "Exploratory Data Analysis",
            "skills": ["Pandas", "NumPy", "Matplotlib", "Seaborn"],
            "topics": ["Data Cleaning & Preprocessing", "Statistical Data Visualization", "Hypothesis Testing"]
        },
        {
            "stage": 3,
            "title": "Machine Learning & Predictive Modeling",
            "skills": ["Scikit-Learn", "Machine Learning"],
            "topics": ["Supervised & Unsupervised Learning", "Feature Selection", "Model Validation"]
        },
        {
            "stage": 4,
            "title": "Business Intelligence & Visualization",
            "skills": ["Tableau", "Power BI"],
            "topics": ["Dashboard Creation", "Executive Reporting", "Key Performance Indicators"]
        },
        {
            "stage": 5,
            "title": "Advanced Analytics & Big Data",
            "skills": ["Spark", "Big Data"],
            "topics": ["Distributed Computing", "A/B Testing", "Time Series Forecasting"]
        }
    ]
}

def generate_adaptive_roadmap(target_role: str, user_skills: List[str]) -> Dict[str, Any]:
    """Generates an adaptive roadmap marking completed skills and estimating readiness."""
    normalized_user_skills = {normalize_skill(s) for s in user_skills}
    
    # Match template or build default generic template
    template = ROLE_ROADMAP_TEMPLATES.get(target_role)
    if not template:
        # Default fallback roadmap template
        template = ROLE_ROADMAP_TEMPLATES["Software Developer"]
        
    stages_output = []
    total_stage_skills = 0
    acquired_skills_count = 0
    
    for stage_info in template:
        stage_skills = stage_info["skills"]
        completed_in_stage = []
        pending_in_stage = []
        
        for sk in stage_skills:
            total_stage_skills += 1
            norm_sk = normalize_skill(sk)
            if norm_sk in normalized_user_skills or sk in normalized_user_skills or any(norm_sk.lower() in u.lower() for u in user_skills):
                completed_in_stage.append(sk)
                acquired_skills_count += 1
            else:
                pending_in_stage.append(sk)
                
        is_stage_complete = (len(pending_in_stage) == 0) and (len(completed_in_stage) > 0)
        is_stage_in_progress = len(completed_in_stage) > 0 and len(pending_in_stage) > 0
        
        stages_output.append({
            "stage": stage_info["stage"],
            "title": stage_info["title"],
            "skills": stage_skills,
            "topics": stage_info["topics"],
            "completed_skills": completed_in_stage,
            "pending_skills": pending_in_stage,
            "status": "Completed" if is_stage_complete else ("In Progress" if is_stage_in_progress else "Pending")
        })
        
    progress_percentage = round((acquired_skills_count / total_stage_skills) * 100.0, 1) if total_stage_skills > 0 else 0.0
    
    return {
        "target_role": target_role,
        "overall_progress": progress_percentage,
        "stages": stages_output
    }
