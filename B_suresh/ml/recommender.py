"""
Explainable Multi-Factor AI Job Recommendation Engine.
Calculates compatibility score (0-100%) between User Profile and Job Postings.
"""
from typing import Dict, Any, List, Tuple
import math
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from ml.taxonomy import normalize_skill, extract_skills_from_text

# Configurable Weights
DEFAULT_WEIGHTS = {
    "skill": 0.40,
    "education": 0.15,
    "experience": 0.15,
    "project": 0.10,
    "interest": 0.10,
    "semantic": 0.10
}

def calculate_skill_match(user_skills: List[str], req_skills: List[str], pref_skills: List[str] = None) -> Tuple[float, List[str], List[str]]:
    """Calculates skill compatibility percentage, matching skills, and missing skills."""
    if not req_skills:
        return 100.0, user_skills, []
        
    user_set = {normalize_skill(s) for s in user_skills}
    req_set = {normalize_skill(s) for s in req_skills}
    pref_set = {normalize_skill(s) for s in (pref_skills or [])}
    
    matched_req = user_set.intersection(req_set)
    missing_req = req_set - user_set
    
    req_score = (len(matched_req) / len(req_set)) if req_set else 1.0
    
    # Bonus for preferred skills
    pref_bonus = 0.0
    if pref_set:
        matched_pref = user_set.intersection(pref_set)
        pref_bonus = (len(matched_pref) / len(pref_set)) * 0.15
        
    total_score = min(100.0, (req_score * 100.0) + (pref_bonus * 100.0))
    matching_list = sorted(list(matched_req))
    missing_list = sorted(list(missing_req))
    
    return round(total_score, 1), matching_list, missing_list

def calculate_education_match(user_degree: str, user_branch: str, job_degree_req: str) -> float:
    """Calculates education compatibility percentage."""
    if not job_degree_req or job_degree_req.lower() in ["any", "none", "not required"]:
        return 100.0
        
    u_deg = (user_degree or "").lower()
    u_branch = (user_branch or "").lower()
    j_req = job_degree_req.lower()
    
    # Check degree & branch overlap
    if j_req in u_deg or j_req in u_branch or u_deg in j_req:
        return 100.0
    if "computer" in u_branch or "it" in u_branch or "software" in u_branch or "data" in u_branch:
        if "b.tech" in u_deg or "b.e" in u_deg or "bca" in u_deg or "mca" in u_deg or "m.tech" in u_deg:
            return 90.0
    if u_deg or u_branch:
        return 70.0
    return 40.0

def calculate_experience_match(user_exp_level: str, job_min_years: float) -> float:
    """Calculates experience level compatibility."""
    # Convert exp level string to estimated numeric years
    user_years = 0.0
    level = (user_exp_level or "Fresher").lower()
    if "fresher" in level or "0" in level or "student" in level:
        user_years = 0.5
    elif "1" in level or "junior" in level:
        user_years = 1.5
    elif "2" in level or "mid" in level:
        user_years = 2.5
    elif "3" in level or "senior" in level:
        user_years = 4.0
    else:
        user_years = 1.0
        
    if user_years >= job_min_years:
        return 100.0
    elif job_min_years == 0:
        return 100.0
    else:
        diff = job_min_years - user_years
        score = max(30.0, 100.0 - (diff * 25.0))
        return round(score, 1)

def calculate_project_match(user_projects: List[Dict[str, Any]], req_skills: List[str]) -> Tuple[float, bool]:
    """Calculates how well user project tech stacks align with job requirements."""
    if not user_projects:
        return 50.0, False
        
    req_set = {normalize_skill(s) for s in req_skills}
    if not req_set:
        return 90.0, True
        
    project_techs = set()
    for proj in user_projects:
        tech_list = proj.get("technologies", [])
        if isinstance(tech_list, str):
            tech_list = [t.strip() for t in tech_list.split(",")]
        for t in tech_list:
            project_techs.add(normalize_skill(t))
            
    matched = project_techs.intersection(req_set)
    score = (len(matched) / len(req_set)) * 100.0 if req_set else 80.0
    has_relevant_proj = len(matched) > 0
    return round(min(100.0, score + 20.0 if has_relevant_proj else score), 1), has_relevant_proj

def calculate_interest_match(user_interests: List[str], user_target_role: str, job_title: str, job_category: str) -> float:
    """Calculates interest alignment with job role."""
    interests_str = " ".join(user_interests or []).lower()
    target_role = (user_target_role or "").lower()
    title = (job_title or "").lower()
    cat = (job_category or "").lower()
    
    score = 50.0
    if target_role and (target_role in title or title in target_role):
        score += 35.0
    if cat and cat in interests_str:
        score += 20.0
    for interest in (user_interests or []):
        if interest.lower() in title or interest.lower() in cat:
            score += 15.0
            break
    return min(100.0, score)

def calculate_semantic_match(user_profile_text: str, job_description_text: str) -> float:
    """Calculates TF-IDF cosine similarity between profile summary and job description."""
    if not user_profile_text.strip() or not job_description_text.strip():
        return 65.0
    try:
        vectorizer = TfidfVectorizer(stop_words='english')
        tfidf_matrix = vectorizer.fit_transform([user_profile_text, job_description_text])
        sim = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])[0][0]
        # Scale 0-1 similarity to 40-100 range for sensible UX match display
        scaled = 40.0 + (sim * 60.0)
        return round(min(100.0, max(40.0, scaled)), 1)
    except Exception:
        return 65.0

def evaluate_job_match(user_profile: Dict[str, Any], job: Dict[str, Any], custom_weights: Dict[str, float] = None) -> Dict[str, Any]:
    """
    Computes overall compatibility score and explainability breakdown.
    """
    weights = custom_weights or DEFAULT_WEIGHTS
    
    # Extract profile attributes
    u_skills = user_profile.get("skills", [])
    u_degree = user_profile.get("degree", "")
    u_branch = user_profile.get("branch", "")
    u_exp = user_profile.get("experience_level", "Fresher")
    u_projects = user_profile.get("projects", [])
    u_interests = user_profile.get("interests", [])
    u_target_role = user_profile.get("target_role", "")
    u_bio = user_profile.get("bio", "") + " " + " ".join(u_skills) + " " + u_target_role
    
    # Extract job attributes
    j_req_skills = job.get("required_skills", [])
    j_pref_skills = job.get("preferred_skills", [])
    j_degree_req = job.get("degree_req", "")
    j_min_exp = float(job.get("min_experience", 0))
    j_title = job.get("title", "")
    j_category = job.get("category", "")
    j_desc = job.get("job_desc", "") + " " + " ".join(j_req_skills) + " " + j_title
    
    # Compute factor scores
    skill_score, matching_skills, missing_skills = calculate_skill_match(u_skills, j_req_skills, j_pref_skills)
    edu_score = calculate_education_match(u_degree, u_branch, j_degree_req)
    exp_score = calculate_experience_match(u_exp, j_min_exp)
    proj_score, has_relevant_proj = calculate_project_match(u_projects, j_req_skills)
    interest_score = calculate_interest_match(u_interests, u_target_role, j_title, j_category)
    semantic_score = calculate_semantic_match(u_bio, j_desc)
    
    # Weighted sum calculation
    overall_score = (
        (skill_score * weights["skill"]) +
        (edu_score * weights["education"]) +
        (exp_score * weights["experience"]) +
        (proj_score * weights["project"]) +
        (interest_score * weights["interest"]) +
        (semantic_score * weights["semantic"])
    )
    overall_score = round(min(99.0, max(15.0, overall_score)), 1)
    
    # Build human-readable explainable reasons
    reasons = []
    if len(matching_skills) > 0:
        reasons.append(f"✓ {len(matching_skills)}/{len(j_req_skills or matching_skills)} key skills match ({', '.join(matching_skills[:4])})")
    if edu_score >= 80:
        reasons.append(f"✓ Your educational background ({u_degree} {u_branch}) aligns with job requirements")
    if exp_score >= 80:
        reasons.append(f"✓ Your experience level ({u_exp}) matches the position criteria")
    if has_relevant_proj:
        reasons.append("✓ Relevant project experience found in your portfolio")
    if interest_score >= 80:
        reasons.append(f"✓ Target role aligns directly with position title '{j_title}'")
        
    return {
        "job_id": job.get("id"),
        "job_title": j_title,
        "company": job.get("company_name"),
        "overall_match": overall_score,
        "breakdown": {
            "skill_match": skill_score,
            "education_match": edu_score,
            "experience_match": exp_score,
            "project_match": proj_score,
            "interest_match": interest_score,
            "semantic_match": semantic_score
        },
        "matching_skills": matching_skills,
        "missing_skills": missing_skills,
        "reasons": reasons
    }
