"""
Normalized Skill Taxonomy and Alias Engine for AI CareerGuide.
"""
import re

# Canonical skill taxonomy grouped by category
SKILL_TAXONOMY = {
    "Programming Languages": [
        "Python", "Java", "C++", "C#", "JavaScript", "TypeScript", "Go", "Rust", "PHP", "Ruby", "Swift", "Kotlin", "R", "SQL"
    ],
    "Frameworks & Libraries": [
        "React", "Angular", "Vue.js", "Next.js", "Node.js", "Express.js", "Flask", "FastAPI", "Django",
        "Spring Boot", "ASP.NET", "TensorFlow", "PyTorch", "Scikit-Learn", "Keras", "Pandas", "NumPy", "OpenCV", "Tailwind CSS", "Bootstrap"
    ],
    "Databases": [
        "PostgreSQL", "MySQL", "MongoDB", "SQLite", "Redis", "Oracle", "SQL Server", "Cassandra", "Elasticsearch", "DynamoDB"
    ],
    "Cloud & DevOps": [
        "AWS", "Azure", "Google Cloud", "Docker", "Kubernetes", "Git", "GitHub", "GitLab", "CI/CD", "Terraform", "Jenkins", "Linux"
    ],
    "AI & Data Science": [
        "Machine Learning", "Deep Learning", "Natural Language Processing", "Computer Vision", "Data Analysis",
        "Data Science", "Generative AI", "LLMs", "Reinforcement Learning", "Big Data", "Spark"
    ],
    "Tools & Platforms": [
        "Jira", "Postman", "Figma", "Tableau", "Power BI", "Kafka", "Grafana", "Prometheus", "VS Code"
    ],
    "Soft Skills & Methodologies": [
        "Agile", "Scrum", "Problem Solving", "Communication", "Teamwork", "Leadership", "Critical Thinking", "Project Management"
    ]
}

# Alias map mapping non-standard terms / variants to standard canonical names
SKILL_ALIASES = {
    # Python
    "python": "Python",
    "python 3": "Python",
    "python programming": "Python",
    "python development": "Python",
    "py": "Python",
    
    # Machine Learning & AI
    "ml": "Machine Learning",
    "machine learning": "Machine Learning",
    "supervised learning": "Machine Learning",
    "unsupervised learning": "Machine Learning",
    "deep learning": "Deep Learning",
    "dl": "Deep Learning",
    "neural networks": "Deep Learning",
    "nlp": "Natural Language Processing",
    "natural language processing": "Natural Language Processing",
    "computer vision": "Computer Vision",
    "cv": "Computer Vision",
    "genai": "Generative AI",
    "generative ai": "Generative AI",
    "llm": "LLMs",
    "llms": "LLMs",
    "large language models": "LLMs",
    
    # Frontend / JS / Web
    "react": "React",
    "react.js": "React",
    "react js": "React",
    "reactjs": "React",
    "vue": "Vue.js",
    "vue.js": "Vue.js",
    "vuejs": "Vue.js",
    "angular": "Angular",
    "angularjs": "Angular",
    "next": "Next.js",
    "next.js": "Next.js",
    "nextjs": "Next.js",
    "js": "JavaScript",
    "javascript": "JavaScript",
    "ts": "TypeScript",
    "typescript": "TypeScript",
    "node": "Node.js",
    "node.js": "Node.js",
    "nodejs": "Node.js",
    "express": "Express.js",
    "express.js": "Express.js",
    "expressjs": "Express.js",
    "tailwind": "Tailwind CSS",
    "tailwind css": "Tailwind CSS",
    "tailwindcss": "Tailwind CSS",
    "bootstrap": "Bootstrap",
    
    # Databases
    "postgres": "PostgreSQL",
    "postgresql": "PostgreSQL",
    "postgresql database": "PostgreSQL",
    "mysql": "MySQL",
    "mongo": "MongoDB",
    "mongodb": "MongoDB",
    "sqlite": "SQLite",
    "redis": "Redis",
    "sql": "SQL",
    
    # Cloud & DevOps
    "aws": "AWS",
    "amazon web services": "AWS",
    "gcp": "Google Cloud",
    "google cloud": "Google Cloud",
    "azure": "Azure",
    "microsoft azure": "Azure",
    "docker": "Docker",
    "k8s": "Kubernetes",
    "kubernetes": "Kubernetes",
    "git": "Git",
    "github": "GitHub",
    "ci/cd": "CI/CD",
    "cicd": "CI/CD",
    "linux": "Linux",
    
    # ML Libraries
    "sklearn": "Scikit-Learn",
    "scikit-learn": "Scikit-Learn",
    "scikitlearn": "Scikit-Learn",
    "tensorflow": "TensorFlow",
    "tf": "TensorFlow",
    "pytorch": "PyTorch",
    "torch": "PyTorch",
    "pandas": "Pandas",
    "numpy": "NumPy",
    "fastapi": "FastAPI",
    "flask": "Flask",
    "django": "Django",
    "spring": "Spring Boot",
    "spring boot": "Spring Boot"
}

def normalize_skill(raw_skill: str) -> str:
    """Returns standard canonical skill name for a raw input string."""
    cleaned = raw_skill.strip().lower()
    if cleaned in SKILL_ALIASES:
        return SKILL_ALIASES[cleaned]
    
    # Try finding exact match in canonical skills (case insensitive)
    for category, skills in SKILL_TAXONOMY.items():
        for s in skills:
            if s.lower() == cleaned:
                return s
    
    # Return Title Case if unknown
    return raw_skill.strip().title()

def extract_skills_from_text(text: str) -> list[str]:
    """Extracts known taxonomy skills from arbitrary text (resume, bio, project desc)."""
    extracted = set()
    lowercased_text = f" {text.lower()} "
    
    # Check all aliases
    for alias, canonical in SKILL_ALIASES.items():
        pattern = r'(?i)\b' + re.escape(alias) + r'\b'
        if re.search(pattern, lowercased_text):
            extracted.add(canonical)
            
    # Check all canonical taxonomy skills
    for category, skills in SKILL_TAXONOMY.items():
        for s in skills:
            pattern = r'(?i)\b' + re.escape(s.lower()) + r'\b'
            if re.search(pattern, lowercased_text):
                extracted.add(s)
                
    return sorted(list(extracted))
