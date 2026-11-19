"""
Data-Driven Skill Dependency Graph & Priority Scoring Engine for AI CareerGuide.
"""
from typing import Dict, Any, List, Set
from sqlalchemy.orm import Session
from backend.app.models import Skill, SkillCategory, SkillPrerequisite, SkillDependency, CareerRole, Job, UserSkillProgress
from ml.taxonomy import normalize_skill, SKILL_TAXONOMY

def get_job_market_demand(db: Session) -> Dict[str, float]:
    """
    Calculates the actual percentage of active job postings in database requiring each skill.
    """
    jobs = db.query(Job).all()
    total_jobs = len(jobs)
    if total_jobs == 0:
        return {}
        
    skill_counts = {}
    for j in jobs:
        req_skills = [normalize_skill(s.strip()) for s in (j.required_skills or "").split(",") if s.strip()]
        pref_skills = [normalize_skill(s.strip()) for s in (j.preferred_skills or "").split(",") if s.strip()]
        
        all_j_skills = set(req_skills + pref_skills)
        for sk in all_j_skills:
            skill_counts[sk] = skill_counts.get(sk, 0) + 1
            
    demand_percentages = {}
    for sk, count in skill_counts.items():
        demand_percentages[sk] = round((count / total_jobs) * 100.0, 1)
        
    return demand_percentages

# Predefined Skill Dependency Trees per Career Role
ROLE_DEPENDENCY_TREES = {
    "Software Developer": [
        {"name": "Python", "category": "Programming", "difficulty": "Beginner", "parents": [], "why": "Core foundational language for problem solving and backend development."},
        {"name": "Git", "category": "Version Control", "difficulty": "Beginner", "parents": [], "why": "Industry standard version control for tracking code changes."},
        {"name": "Data Structures & Algorithms", "category": "Data Structures & Algorithms", "difficulty": "Intermediate", "parents": ["Python"], "why": "Essential for optimal memory and computational performance."},
        {"name": "SQL", "category": "Database", "difficulty": "Beginner", "parents": ["Python"], "why": "Used to store and query relational business data."},
        {"name": "REST API", "category": "Backend Development", "difficulty": "Intermediate", "parents": ["Python", "SQL"], "why": "Interface enabling frontend and mobile applications to communicate with servers."},
        {"name": "PostgreSQL", "category": "Database", "difficulty": "Intermediate", "parents": ["SQL"], "why": "Enterprise relational database with JSON & spatial query support."},
        {"name": "Docker", "category": "DevOps", "difficulty": "Intermediate", "parents": ["REST API"], "why": "Containerization tool ensuring consistent software deployment across environments."},
        {"name": "AWS", "category": "Cloud Computing", "difficulty": "Advanced", "parents": ["Docker"], "why": "Cloud infrastructure for hosting scalable cloud microservices."}
    ],
    "Backend Developer": [
        {"name": "Python", "category": "Programming", "difficulty": "Beginner", "parents": [], "why": "Primary backend scripting language."},
        {"name": "SQL", "category": "Database", "difficulty": "Beginner", "parents": [], "why": "Relational data querying language."},
        {"name": "Flask", "category": "Backend Development", "difficulty": "Intermediate", "parents": ["Python"], "why": "Lightweight web framework for building microservice endpoints."},
        {"name": "FastAPI", "category": "Backend Development", "difficulty": "Intermediate", "parents": ["Python"], "why": "Modern high-performance async web framework."},
        {"name": "REST API", "category": "Backend Development", "difficulty": "Intermediate", "parents": ["Flask", "FastAPI"], "why": "Standard client-server communication architecture."},
        {"name": "PostgreSQL", "category": "Database", "difficulty": "Intermediate", "parents": ["SQL"], "why": "Advanced open-source relational database."},
        {"name": "Redis", "category": "Database", "difficulty": "Intermediate", "parents": ["PostgreSQL"], "why": "In-memory caching store to accelerate API response times."},
        {"name": "Docker", "category": "DevOps", "difficulty": "Intermediate", "parents": ["REST API"], "why": "Container technology isolating application runtime environments."},
        {"name": "CI/CD", "category": "DevOps", "difficulty": "Advanced", "parents": ["Docker"], "why": "Automated build, test, and release pipelines."}
    ],
    "Machine Learning Engineer": [
        {"name": "Python", "category": "Programming", "difficulty": "Beginner", "parents": [], "why": "De-facto programming language for Machine Learning and AI."},
        {"name": "Git", "category": "Version Control", "difficulty": "Beginner", "parents": [], "why": "Version control for tracking code and ML pipeline experiments."},
        {"name": "Mathematics", "category": "Machine Learning", "difficulty": "Intermediate", "parents": ["Python"], "why": "Linear algebra, calculus, and probability underlying ML algorithms."},
        {"name": "NumPy", "category": "Data Science", "difficulty": "Beginner", "parents": ["Python"], "why": "Vectorized numerical computing and matrix manipulation library."},
        {"name": "Pandas", "category": "Data Science", "difficulty": "Beginner", "parents": ["NumPy"], "why": "Data wrangling, cleaning, and tabular data analysis."},
        {"name": "Scikit-Learn", "category": "Machine Learning", "difficulty": "Intermediate", "parents": ["Pandas", "Mathematics"], "why": "Core toolkit for regression, classification, and clustering algorithms."},
        {"name": "TensorFlow", "category": "Deep Learning", "difficulty": "Advanced", "parents": ["Scikit-Learn"], "why": "Production deep learning framework for neural network models."},
        {"name": "PyTorch", "category": "Deep Learning", "difficulty": "Advanced", "parents": ["Scikit-Learn"], "why": "Flexible deep learning framework favored in AI research and production."},
        {"name": "FastAPI", "category": "Backend Development", "difficulty": "Intermediate", "parents": ["Python"], "why": "Used to package trained ML models into REST endpoints."},
        {"name": "Docker", "category": "DevOps", "difficulty": "Intermediate", "parents": ["FastAPI"], "why": "Packaging ML model containers for reproducible MLOps deployment."}
    ],
    "Frontend Developer": [
        {"name": "HTML", "category": "Frontend Development", "difficulty": "Beginner", "parents": [], "why": "Semantic structural markup language for the Web."},
        {"name": "CSS", "category": "Frontend Development", "difficulty": "Beginner", "parents": ["HTML"], "why": "Styling, layout design, and responsive grid presentation."},
        {"name": "JavaScript", "category": "Programming", "difficulty": "Beginner", "parents": ["HTML", "CSS"], "why": "Core interactive scripting language of the Web browser."},
        {"name": "TypeScript", "category": "Programming", "difficulty": "Intermediate", "parents": ["JavaScript"], "why": "Strongly typed superset of JavaScript preventing runtime bugs."},
        {"name": "React", "category": "Frontend Development", "difficulty": "Intermediate", "parents": ["JavaScript"], "why": "Component-driven UI library used by top global applications."},
        {"name": "Tailwind CSS", "category": "Frontend Development", "difficulty": "Intermediate", "parents": ["CSS"], "why": "Utility-first CSS framework for rapid modern UI styling."},
        {"name": "Next.js", "category": "Frontend Development", "difficulty": "Advanced", "parents": ["React"], "why": "Full-stack React framework with server-side rendering and SEO optimization."}
    ],
    "Data Scientist": [
        {"name": "Python", "category": "Programming", "difficulty": "Beginner", "parents": [], "why": "Primary analytical programming language."},
        {"name": "SQL", "category": "Database", "difficulty": "Beginner", "parents": [], "why": "Used to query enterprise data warehouses."},
        {"name": "Pandas", "category": "Data Science", "difficulty": "Beginner", "parents": ["Python"], "why": "Data cleaning and exploratory data analysis."},
        {"name": "Statistics", "category": "Machine Learning", "difficulty": "Intermediate", "parents": ["Python"], "why": "Hypothesis testing, confidence intervals, and statistical modeling."},
        {"name": "Scikit-Learn", "category": "Machine Learning", "difficulty": "Intermediate", "parents": ["Pandas", "Statistics"], "why": "Supervised & unsupervised predictive modeling toolkit."},
        {"name": "Tableau", "category": "Tools & Platforms", "difficulty": "Intermediate", "parents": ["SQL"], "why": "Business intelligence dashboard storytelling."}
    ]
}

def generate_personalized_skill_map(user_id: int, target_role: str, user_skills: List[str], db: Session) -> Dict[str, Any]:
    """
    Builds an application-owned personalized Skill Map graph, category progress, and priority list.
    """
    user_skill_set = {normalize_skill(s) for s in user_skills}
    
    # Retrieve user specific progress records from database
    user_progress_records = db.query(UserSkillProgress).filter(UserSkillProgress.user_id == user_id).all()
    progress_status_map = {p.skill_id: p.status for p in user_progress_records}
    
    # Fetch job market demand percentages from database jobs
    job_demand = get_job_market_demand(db)
    
    # Match dependency tree template or fallback to Backend/Software Developer
    tree = ROLE_DEPENDENCY_TREES.get(target_role)
    if not tree:
        tree = ROLE_DEPENDENCY_TREES["Software Developer"]
        
    nodes = []
    edges = []
    category_totals = {}
    category_mastered = {}
    
    for item in tree:
        sk_name = item["name"]
        cat = item["category"]
        diff = item["difficulty"]
        parents = item["parents"]
        why = item["why"]
        
        norm_name = normalize_skill(sk_name)
        is_mastered = norm_name in user_skill_set or sk_name in user_skill_set
        
        # Calculate status
        status = "mastered" if is_mastered else "missing"
        
        # Check prerequisites status
        parents_mastered = all(normalize_skill(p) in user_skill_set or p in user_skill_set for p in parents)
        unlocked = len(parents) == 0 or parents_mastered
        
        # Calculate Priority Score (Importance + Unlocked + Job Demand %)
        demand_pct = job_demand.get(norm_name, 65.0)
        priority = "HIGH" if (demand_pct >= 60 and unlocked and not is_mastered) else ("MEDIUM" if not is_mastered else "LOW")
        
        # Track category progress
        category_totals[cat] = category_totals.get(cat, 0) + 1
        if is_mastered:
            category_mastered[cat] = category_mastered.get(cat, 0) + 1
            
        node_id = f"node-{len(nodes) + 1}"
        nodes.append({
            "id": node_id,
            "name": sk_name,
            "category": cat,
            "difficulty": diff,
            "status": status,  # "mastered" 🟢, "missing" 🔴, "learning" 🔵
            "priority": priority,
            "unlocked": unlocked,
            "why_learn": why,
            "prerequisites": parents,
            "job_demand_percentage": demand_pct,
            "estimated_hours": 25 if diff == "Intermediate" else (45 if diff == "Advanced" else 15)
        })
        
        # Create edges to parent nodes
        for p in parents:
            parent_node = next((n for n in nodes if n["name"] == p), None)
            if parent_node:
                edges.append({
                    "source": parent_node["id"],
                    "target": node_id
                })

    # Calculate Category Progress Percentages
    category_progress = []
    for cat, total in category_totals.items():
        done = category_mastered.get(cat, 0)
        pct = round((done / total) * 100.0, 1)
        category_progress.append({
            "category": cat,
            "total_skills": total,
            "mastered_skills": done,
            "progress_percentage": pct
        })
        
    mastered_count = sum(1 for n in nodes if n["status"] == "mastered")
    total_count = len(nodes)
    overall_pct = round((mastered_count / total_count) * 100.0, 1) if total_count > 0 else 0.0
    
    # Extract priority missing skills
    priority_missing = [n["name"] for n in nodes if n["status"] == "missing" and n["unlocked"]]
    
    return {
        "target_role": target_role,
        "overall_progress_percentage": overall_pct,
        "mastered_skills_count": mastered_count,
        "missing_skills_count": total_count - mastered_count,
        "category_progress": category_progress,
        "priority_learning_skills": priority_missing[:4],
        "nodes": nodes,
        "edges": edges
    }

def analyze_career_switching(user_skills: List[str], current_role: str, target_role: str, db: Session) -> Dict[str, Any]:
    """
    Calculates transferable skills vs missing new skills when switching career paths.
    """
    user_skill_set = {normalize_skill(s) for s in user_skills}
    
    target_tree = ROLE_DEPENDENCY_TREES.get(target_role, ROLE_DEPENDENCY_TREES["Software Developer"])
    target_skill_names = [item["name"] for item in target_tree]
    
    transferable = []
    needed = []
    
    for sk in target_skill_names:
        norm = normalize_skill(sk)
        if norm in user_skill_set or sk in user_skill_set:
            transferable.append(sk)
        else:
            needed.append(sk)
            
    transferability_score = round((len(transferable) / len(target_skill_names)) * 100.0, 1) if target_skill_names else 0.0
    
    return {
        "current_role": current_role,
        "target_role": target_role,
        "transferability_score": transferability_score,
        "transferable_skills": transferable,
        "new_skills_to_learn": needed,
        "estimated_transition_weeks": max(4, len(needed) * 3)
    }
