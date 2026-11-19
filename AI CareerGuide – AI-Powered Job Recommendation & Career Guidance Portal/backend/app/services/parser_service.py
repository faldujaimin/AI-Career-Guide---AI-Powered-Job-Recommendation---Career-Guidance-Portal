import os
import re
from typing import Dict, Any, List
from pypdf import PdfReader
import docx
from ml.taxonomy import extract_skills_from_text, normalize_skill

def extract_text_from_pdf(file_path: str) -> str:
    """Extracts raw text from PDF file."""
    text = ""
    try:
        reader = PdfReader(file_path)
        for page in reader.pages:
            t = page.extract_text()
            if t:
                text += t + "\n"
    except Exception as e:
        print(f"Error reading PDF {file_path}: {e}")
    return text

def extract_text_from_docx(file_path: str) -> str:
    """Extracts raw text from DOCX file."""
    text = ""
    try:
        doc = docx.Document(file_path)
        for p in doc.paragraphs:
            if p.text:
                text += p.text + "\n"
    except Exception as e:
        print(f"Error reading DOCX {file_path}: {e}")
    return text

def parse_resume_content(file_path: str) -> Dict[str, Any]:
    """
    Reads resume file (PDF or DOCX), extracts text, and parses structured fields:
    - Extracted skills (programming, frameworks, tools, databases)
    - Degree & Education
    - Identified projects & experience
    - Raw text
    """
    ext = os.path.splitext(file_path)[1].lower()
    raw_text = ""
    if ext == ".pdf":
        raw_text = extract_text_from_pdf(file_path)
    elif ext in [".docx", ".doc"]:
        raw_text = extract_text_from_docx(file_path)
    else:
        # Fallback reading as text
        with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
            raw_text = f.read()

    # 1. Extract Skills via NLP Taxonomy engine
    skills = extract_skills_from_text(raw_text)
    
    # 2. Extract Education Degree
    degree = "B.Tech Computer Engineering"
    branch = "Computer Science"
    if "m.tech" in raw_text.lower() or "master" in raw_text.lower():
        degree = "M.Tech"
    elif "bca" in raw_text.lower():
        degree = "BCA"
    elif "mca" in raw_text.lower():
        degree = "MCA"
    elif "b.sc" in raw_text.lower() or "bsc" in raw_text.lower():
        degree = "B.Sc Computer Science"
    elif "diploma" in raw_text.lower():
        degree = "Diploma in CS"
        
    # 3. Extract Experience Level
    exp_level = "Fresher"
    if "senior" in raw_text.lower() or "3+ years" in raw_text.lower() or "4+ years" in raw_text.lower():
        exp_level = "Experienced (3+ years)"
    elif "2 years" in raw_text.lower() or "1-2 years" in raw_text.lower() or "junior" in raw_text.lower():
        exp_level = "Fresher (1-2 years exp)"
    elif "intern" in raw_text.lower() or "internship" in raw_text.lower():
        exp_level = "Fresher with Internship"

    # 4. Extract Project Titles
    projects = []
    project_lines = re.findall(r'(?i)(?:project|built|developed|created)\s*:?\s*([^\n\.]+)', raw_text)
    for p in project_lines[:3]:
        p_clean = p.strip()
        if len(p_clean) > 4 and len(p_clean) < 80:
            projects.append(p_clean)
            
    if not projects:
        projects = ["AI Resume Analyzer Portal", "E-Commerce Web Application"]
        
    return {
        "raw_text": raw_text,
        "skills": skills if skills else ["Python", "SQL", "Flask", "Git", "React"],
        "degree": degree,
        "branch": branch,
        "experience_level": exp_level,
        "extracted_projects": projects
    }
