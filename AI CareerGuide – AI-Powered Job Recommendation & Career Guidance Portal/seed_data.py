import sys
import os
import json
from datetime import datetime, timedelta

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from backend.app.database import engine, Base, SessionLocal
from backend.app.models import (
    User, Profile, UserSkill, Project, Experience, Company, Job, CareerRole,
    SkillCategory, Skill, InterviewQuestion, Application, SavedJob, JobAlert
)
from backend.app.services.auth_service import hash_password

def seed_database():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    
    print("Seeding extended dataset for AI CareerGuide platform...")
    
    # 1. Seed 19 Skill Categories
    categories = [
        "Programming", "Web Development", "Backend Development", "Frontend Development",
        "Database", "Data Structures & Algorithms", "Machine Learning", "Artificial Intelligence",
        "Deep Learning", "Cloud Computing", "DevOps", "Cybersecurity", "Mobile Development",
        "Game Development", "Testing", "Version Control", "System Design", "Soft Skills", "Tools & Platforms"
    ]
    
    for cat_name in categories:
        existing_cat = db.query(SkillCategory).filter(SkillCategory.name == cat_name).first()
        if not existing_cat:
            db.add(SkillCategory(name=cat_name, description=f"Skill domain for {cat_name}"))
    db.commit()
    print(f"Seeded {len(categories)} Skill Categories")

    # 2. Seed Career Roles
    career_roles_data = [
        {
            "title": "Software Developer", "category": "Programming",
            "description": "Designs, builds, and maintains software applications across web, desktop, and cloud systems.",
            "avg_salary": "$85,000 - $130,000 / yr", "demand_level": "High",
            "required_skills": "Python, SQL, Git, DSA, REST API, Docker",
            "common_technologies": "Python, Java, Git, PostgreSQL, Docker, AWS",
            "typical_responsibilities": "Write clean modular code; Design REST APIs; Conduct code reviews",
            "suggested_projects": "Full-Stack Task Manager; Real-Time Chat Portal"
        },
        {
            "title": "Backend Developer", "category": "Backend Development",
            "description": "Engineers server-side application logic, database architectures, and RESTful web services.",
            "avg_salary": "$90,000 - $140,000 / yr", "demand_level": "Very High",
            "required_skills": "Python, SQL, Flask, FastAPI, REST API, PostgreSQL, Docker, Redis",
            "common_technologies": "Python, Node.js, FastAPI, PostgreSQL, Redis, Docker, CI/CD",
            "typical_responsibilities": "Build scalable API endpoints; Optimize SQL queries; Implement authentication",
            "suggested_projects": "E-Commerce Microservice API; Distributed Caching System"
        },
        {
            "title": "Frontend Developer", "category": "Frontend Development",
            "description": "Crafts interactive, responsive web interfaces and client-side applications.",
            "avg_salary": "$80,000 - $125,000 / yr", "demand_level": "High",
            "required_skills": "HTML, CSS, JavaScript, React, Tailwind CSS, TypeScript",
            "common_technologies": "React, Next.js, TypeScript, Tailwind CSS, HTML5, CSS3",
            "typical_responsibilities": "Build reusable UI components; Integrate REST APIs; Ensure responsive mobile UI",
            "suggested_projects": "Interactive Portfolio; Real-Time Analytics Dashboard"
        },
        {
            "title": "Full Stack Developer", "category": "Web Development",
            "description": "Develops both client frontend user interfaces and server-side backend databases.",
            "avg_salary": "$95,000 - $145,000 / yr", "demand_level": "Extremely High",
            "required_skills": "JavaScript, React, Node.js, Express.js, Python, PostgreSQL, Docker",
            "common_technologies": "React, Node.js, Python, PostgreSQL, Docker, Git",
            "typical_responsibilities": "Engineer complete end-to-end web features; Deploy cloud servers",
            "suggested_projects": "Full-Stack SaaS Platform; Collaborative Workspace App"
        },
        {
            "title": "Python Developer", "category": "Programming",
            "description": "Specializes in writing scalable Python code for backend APIs, data pipelines, and automation scripts.",
            "avg_salary": "$85,000 - $130,000 / yr", "demand_level": "High",
            "required_skills": "Python, Django, Flask, FastAPI, SQL, Git, PyTest",
            "common_technologies": "Python, FastAPI, Django, PostgreSQL, Docker",
            "typical_responsibilities": "Write clean Python modules; Build web APIs; Create web scrapers & ETL scripts",
            "suggested_projects": "Automated Web Scraper API; Flask SaaS Boilerplate"
        },
        {
            "title": "Machine Learning Engineer", "category": "Machine Learning",
            "description": "Researches, builds, and deploys predictive machine learning models and MLOps pipelines.",
            "avg_salary": "$110,000 - $165,000 / yr", "demand_level": "Extremely High",
            "required_skills": "Python, NumPy, Pandas, Scikit-Learn, Mathematics, TensorFlow, PyTorch, FastAPI, Docker",
            "common_technologies": "Python, Scikit-Learn, PyTorch, TensorFlow, FastAPI, Docker",
            "typical_responsibilities": "Feature-engineer raw data; Train & evaluate ML models; Deploy inference APIs",
            "suggested_projects": "AI Resume & Career Engine; Customer Churn Predictor"
        },
        {
            "title": "Data Scientist", "category": "Machine Learning",
            "description": "Extracts actionable business insights using statistical modeling and machine learning.",
            "avg_salary": "$100,000 - $150,000 / yr", "demand_level": "High",
            "required_skills": "Python, SQL, R, Pandas, NumPy, Statistics, Scikit-Learn, Tableau",
            "common_technologies": "Python, Pandas, Scikit-Learn, SQL, Tableau, Jupyter",
            "typical_responsibilities": "Conduct exploratory data analysis; Perform hypothesis testing; Build predictive models",
            "suggested_projects": "E-Commerce Customer Segmentation; Stock Market Analytics"
        },
        {
            "title": "Data Analyst", "category": "Database",
            "description": "Transforms raw operational data into interactive executive reports and business intelligence dashboards.",
            "avg_salary": "$65,000 - $95,000 / yr", "demand_level": "High",
            "required_skills": "SQL, Python, Pandas, Tableau, Power BI, Excel",
            "common_technologies": "SQL, Excel, Tableau, Power BI, Python",
            "typical_responsibilities": "Write complex SQL queries; Build KPI dashboards; Report metrics to stakeholders",
            "suggested_projects": "Sales Performance Dashboard; User Retention Report"
        },
        {
            "title": "AI Engineer", "category": "Artificial Intelligence",
            "description": "Specializes in Generative AI, Large Language Models (LLMs), Computer Vision, and AI API integrations.",
            "avg_salary": "$120,000 - $180,000 / yr", "demand_level": "Extremely High",
            "required_skills": "Python, Generative AI, LLMs, PyTorch, Transformers, LangChain, FastAPI, Vector Databases",
            "common_technologies": "Python, PyTorch, OpenAI API, Hugging Face, Qdrant, FastAPI",
            "typical_responsibilities": "Fine-tune LLM models; Build RAG retrieval pipelines; Deploy production AI agents",
            "suggested_projects": "RAG Document Q&A Agent; Autonomous Coding Assistant"
        },
        {
            "title": "DevOps Engineer", "category": "DevOps",
            "description": "Automates cloud deployment infrastructure, CI/CD pipelines, and container orchestration.",
            "avg_salary": "$105,000 - $155,000 / yr", "demand_level": "High",
            "required_skills": "Linux, Git, Docker, Kubernetes, CI/CD, Terraform, AWS, Jenkins",
            "common_technologies": "Docker, Kubernetes, AWS, Terraform, GitHub Actions, Linux",
            "typical_responsibilities": "Maintain cloud servers; Build automated CI/CD deployment pipelines; Monitor infrastructure",
            "suggested_projects": "Automated Kubernetes Cluster Setup; GitOps CI/CD Pipeline"
        }
    ]

    for r_data in career_roles_data:
        existing = db.query(CareerRole).filter(CareerRole.title == r_data["title"]).first()
        if not existing:
            cr = CareerRole(
                title=r_data["title"], category=r_data["category"], description=r_data["description"],
                avg_salary=r_data["avg_salary"], demand_level=r_data["demand_level"],
                required_skills=r_data["required_skills"], common_technologies=r_data["common_technologies"],
                typical_responsibilities=r_data["typical_responsibilities"], suggested_projects=r_data["suggested_projects"]
            )
            db.add(cr)
    db.commit()
    print(f"Seeded {len(career_roles_data)} Career Roles")

    # 3. Seed Companies
    companies_data = [
        {
            "name": "Tech Corp AI",
            "industry": "Artificial Intelligence & Cloud",
            "size": "250-500",
            "location": "Bengaluru, Karnataka, India",
            "website": "https://techcorp-ai.example.com",
            "description": "Pioneering state-of-the-art enterprise AI, machine learning pipelines, and predictive cloud software.",
            "logo_url": "https://images.unsplash.com/photo-1618005182384-a83a8bd57fbe?w=100&auto=format&fit=crop&q=80",
            "is_verified": True
        },
        {
            "name": "DataGenius Inc",
            "industry": "Big Data & Business Intelligence",
            "size": "500-1000",
            "location": "Hyderabad, Telangana, India",
            "website": "https://datagenius.example.com",
            "description": "Global leader in real-time data warehousing, stream processing, and deep predictive business analytics.",
            "logo_url": "https://images.unsplash.com/photo-1551288049-bebda4e38f71?w=100&auto=format&fit=crop&q=80",
            "is_verified": True
        },
        {
            "name": "CloudScale Systems",
            "industry": "Cloud Infrastructure & DevOps",
            "size": "100-250",
            "location": "Pune, Maharashtra, India",
            "website": "https://cloudscale.example.com",
            "description": "Automating cloud operations, microservices mesh, Kubernetes deployments, and zero-downtime CI/CD.",
            "logo_url": "https://images.unsplash.com/photo-1451187580459-43490279c0fa?w=100&auto=format&fit=crop&q=80",
            "is_verified": True
        },
        {
            "name": "NextGen Web Labs",
            "industry": "FinTech & Web SaaS",
            "size": "50-100",
            "location": "Remote / Bengaluru, India",
            "website": "https://nextgenweb.example.com",
            "description": "Building lightning-fast modern SaaS web applications, payment engines, and collaborative workflows.",
            "logo_url": "https://images.unsplash.com/photo-1460925895917-afdab827c52f?w=100&auto=format&fit=crop&q=80",
            "is_verified": True
        },
        {
            "name": "Aether Dynamics",
            "industry": "Autonomous Robotics & AI",
            "size": "50-150",
            "location": "Bengaluru, Karnataka, India",
            "website": "https://aetherdynamics.example.com",
            "description": "Designing autonomous systems, edge AI inference, and robotic perception hardware and software.",
            "logo_url": "https://images.unsplash.com/photo-1485827404703-89b55fcc595e?w=100&auto=format&fit=crop&q=80",
            "is_verified": True
        },
        {
            "name": "SecurePulse Cybersecurity",
            "industry": "Cybersecurity & InfoSec",
            "size": "100-250",
            "location": "Delhi NCR, India",
            "website": "https://securepulse.example.com",
            "description": "Next-generation endpoint defense, automated penetration testing, and zero-trust security architecture.",
            "logo_url": "https://images.unsplash.com/photo-1563986768609-322da13575f3?w=100&auto=format&fit=crop&q=80",
            "is_verified": True
        }
    ]

    comp_map = {}
    for c_data in companies_data:
        comp = db.query(Company).filter(Company.name == c_data["name"]).first()
        if not comp:
            comp = Company(
                name=c_data["name"],
                industry=c_data["industry"],
                size=c_data["size"],
                location=c_data["location"],
                website=c_data["website"],
                description=c_data["description"],
                logo_url=c_data["logo_url"],
                is_verified=c_data["is_verified"]
            )
            db.add(comp)
            db.commit()
            db.refresh(comp)
        else:
            comp.industry = c_data["industry"]
            comp.size = c_data["size"]
            comp.location = c_data["location"]
            comp.description = c_data["description"]
            comp.is_verified = c_data["is_verified"]
            db.commit()
        comp_map[c_data["name"]] = comp

    print(f"Verified & seeded {len(comp_map)} Companies")

    # 4. Seed Diverse Job Listings
    jobs_data = [
        {
            "company": "Tech Corp AI",
            "title": "Machine Learning Engineer",
            "category": "Machine Learning",
            "job_type": "Full Time",
            "location": "Bengaluru, Karnataka",
            "city": "Bengaluru", "state": "Karnataka", "country": "India",
            "work_mode": "Hybrid",
            "salary_min": 1400000, "salary_max": 2200000, "currency": "INR",
            "min_experience": 0.0, "max_experience": 2.0, "degree_req": "B.Tech Computer Science / AI",
            "required_skills": "Python, Machine Learning, Scikit-Learn, PyTorch, Docker",
            "preferred_skills": "FastAPI, MLflow, AWS, Vector Databases",
            "job_desc": "Design, fine-tune, and deploy machine learning models at scale for predictive enterprise workloads.",
            "responsibilities": "Develop model pipelines using Scikit-Learn and PyTorch\nEvaluate precision, recall, and ROC-AUC benchmarks\nPackage model services into Docker containers for cloud deployment\nCollaborate with backend teams to integrate REST APIs",
            "qualifications": "Strong proficiency in Python and statistical modeling\nHands-on experience with NumPy, Pandas, and Scikit-Learn\nBasic familiarity with Docker and Linux",
            "benefits": "Competitive compensation + ESOPs\nFlexible work hours & hybrid policy\nHealth insurance & learning allowance",
            "deadline": "2026-11-30"
        },
        {
            "company": "Tech Corp AI",
            "title": "Python Backend Engineer",
            "category": "Backend Development",
            "job_type": "Full Time",
            "location": "Bengaluru, Karnataka",
            "city": "Bengaluru", "state": "Karnataka", "country": "India",
            "work_mode": "Hybrid",
            "salary_min": 1000000, "salary_max": 1800000, "currency": "INR",
            "min_experience": 0.0, "max_experience": 2.0, "degree_req": "B.Tech / B.E. / BCA / MCA",
            "required_skills": "Python, FastAPI, SQL, PostgreSQL, REST API, Git",
            "preferred_skills": "Docker, Redis, PyTest, Celery",
            "job_desc": "Build scalable, high-throughput microservices and RESTful API endpoints powering AI applications.",
            "responsibilities": "Design and maintain high-performance FastAPI backends\nOptimize complex PostgreSQL relational schemas and queries\nWrite comprehensive unit and integration test suites using PyTest\nImplement secure JWT authentication and role-based access control",
            "qualifications": "Solid fundamentals in Python and object-oriented design\nProficient in SQL query optimization and ORMs like SQLAlchemy\nExperience with Git version control and collaborative PRs",
            "benefits": "Hybrid work model (3 days office, 2 days remote)\nQuarterly skill bonus & wellness stipend",
            "deadline": "2026-10-31"
        },
        {
            "company": "DataGenius Inc",
            "title": "Junior Data Scientist",
            "category": "Machine Learning",
            "job_type": "Full Time",
            "location": "Hyderabad, Telangana",
            "city": "Hyderabad", "state": "Telangana", "country": "India",
            "work_mode": "On-site",
            "salary_min": 900000, "salary_max": 1500000, "currency": "INR",
            "min_experience": 0.0, "max_experience": 1.5, "degree_req": "B.Tech / M.Sc Statistics or CS",
            "required_skills": "Python, SQL, Pandas, NumPy, Scikit-Learn, Statistics",
            "preferred_skills": "Tableau, Matplotlib, Power BI, BigQuery",
            "job_desc": "Transform unstructured enterprise data into predictive insights, business KPIs, and statistical models.",
            "responsibilities": "Cleanse and preprocess multi-source datasets\nExecute exploratory data analysis and hypothesis testing\nBuild regression and classification models to forecast customer behaviors\nPresent findings visually to cross-functional product stakeholders",
            "qualifications": "Strong understanding of probability distributions and statistical inference\nComfortable with Pandas dataframe manipulation\nGood presentation and communication skills",
            "benefits": "Relocation assistance to Hyderabad\nComprehensive medical coverage\nAnnual learning budget for certifications",
            "deadline": "2026-11-15"
        },
        {
            "company": "NextGen Web Labs",
            "title": "Frontend React Developer",
            "category": "Frontend Development",
            "job_type": "Full Time",
            "location": "Remote / Bengaluru",
            "city": "Bengaluru", "state": "Karnataka", "country": "India",
            "work_mode": "Remote",
            "salary_min": 850000, "salary_max": 1400000, "currency": "INR",
            "min_experience": 0.0, "max_experience": 2.0, "degree_req": "Bachelor's in Computer Science or related",
            "required_skills": "JavaScript, React, HTML, CSS, Tailwind CSS, REST API",
            "preferred_skills": "TypeScript, Next.js, Redux Toolkit, Figma",
            "job_desc": "Create slick, responsive, and visually stunning web interfaces for modern SaaS web applications.",
            "responsibilities": "Develop modular, reusable UI components in React and Tailwind CSS\nIntegrate backend REST endpoints and handle loading/error states gracefully\nEnsure cross-browser compatibility and snappy 60fps animations\nParticipate in daily agile standups and sprint planning",
            "qualifications": "Strong grasp of modern ES6+ JavaScript and React Hooks\nEye for UI design details, spacing, and micro-interactions\nExperience with Git and responsive mobile-first layouts",
            "benefits": "100% Remote flexibility\nHome office setup stipend\nUnlimited paid time off (PTO)",
            "deadline": "2026-10-20"
        },
        {
            "company": "NextGen Web Labs",
            "title": "Full Stack Software Engineer",
            "category": "Web Development",
            "job_type": "Full Time",
            "location": "Remote / Bengaluru",
            "city": "Bengaluru", "state": "Karnataka", "country": "India",
            "work_mode": "Hybrid",
            "salary_min": 1100000, "salary_max": 1900000, "currency": "INR",
            "min_experience": 0.5, "max_experience": 2.5, "degree_req": "B.Tech Computer Science / IT",
            "required_skills": "JavaScript, React, Node.js, Python, PostgreSQL, Git",
            "preferred_skills": "Docker, Tailwind CSS, Redis, AWS",
            "job_desc": "Own features end-to-end from database migrations to responsive React frontends in an agile startup team.",
            "responsibilities": "Architect end-to-end features spanning frontend React and backend Python/Node.js\nWrite database migrations and maintain data integrity in PostgreSQL\nImplement clean APIs with authentication and rate limiting\nReview teammate code and participate in architecture discussions",
            "qualifications": "Experience building full-stack web applications\nComfortable with both client-side and server-side debugging\nPassion for shipping fast and iterating with users",
            "benefits": "Startup equity options (ESOPs)\nMacBook Pro provided\nHealth & gym reimbursements",
            "deadline": "2026-11-25"
        },
        {
            "company": "CloudScale Systems",
            "title": "Cloud DevOps Engineer",
            "category": "DevOps",
            "job_type": "Full Time",
            "location": "Pune, Maharashtra",
            "city": "Pune", "state": "Maharashtra", "country": "India",
            "work_mode": "Hybrid",
            "salary_min": 1200000, "salary_max": 2000000, "currency": "INR",
            "min_experience": 1.0, "max_experience": 3.0, "degree_req": "B.Tech / MCA",
            "required_skills": "Linux, Docker, Git, CI/CD, AWS, Kubernetes, Python",
            "preferred_skills": "Terraform, Ansible, Prometheus, Grafana",
            "job_desc": "Design and maintain automated cloud infrastructure, container orchestration, and continuous delivery pipelines.",
            "responsibilities": "Manage Kubernetes clusters and containerized microservices\nAutomate build and deployment pipelines using GitHub Actions\nMonitor system uptime, latency, and resource metrics\nEnforce cloud security best practices and IAM policies",
            "qualifications": "Strong Linux administration and bash scripting skills\nHands-on experience with Docker and basic Kubernetes concepts\nUnderstanding of AWS cloud compute, storage, and networking",
            "benefits": "Annual performance bonus\nCertification reimbursement (AWS/CKA)\nFlexible work culture",
            "deadline": "2026-12-15"
        },
        {
            "company": "SecurePulse Cybersecurity",
            "title": "Associate Security Analyst",
            "category": "Cybersecurity",
            "job_type": "Full Time",
            "location": "Delhi NCR, India",
            "city": "Noida", "state": "Uttar Pradesh", "country": "India",
            "work_mode": "On-site",
            "salary_min": 800000, "salary_max": 1300000, "currency": "INR",
            "min_experience": 0.0, "max_experience": 1.5, "degree_req": "B.Tech / BCA / Information Security",
            "required_skills": "Cybersecurity, Networking, Linux, Python, Penetration Testing",
            "preferred_skills": "Wireshark, Burp Suite, Metasploit, Cryptography",
            "job_desc": "Identify vulnerabilities, audit web applications, and safeguard critical network infrastructure from threats.",
            "responsibilities": "Execute vulnerability assessments and web application penetration tests\nMonitor security logs for suspicious intrusions or unauthorized access\nWrite Python scripts to automate security scanning and audit tasks\nDocument vulnerability reports and remediation steps for developers",
            "qualifications": "Solid understanding of TCP/IP networking protocols and OSI layers\nFamiliarity with OWASP Top 10 vulnerabilities\nEthical hacking interest and proactive security mindset",
            "benefits": "Security training stipends (CEH / OSCP)\nComprehensive health cover for family\nProvident fund & gratuity",
            "deadline": "2026-11-10"
        },
        {
            "company": "DataGenius Inc",
            "title": "Data Analyst (BI & Dashboards)",
            "category": "Database",
            "job_type": "Full Time",
            "location": "Hyderabad, Telangana",
            "city": "Hyderabad", "state": "Telangana", "country": "India",
            "work_mode": "Hybrid",
            "salary_min": 700000, "salary_max": 1100000, "currency": "INR",
            "min_experience": 0.0, "max_experience": 2.0, "degree_req": "Any Graduate / B.Tech / B.Sc / B.Com",
            "required_skills": "SQL, Python, Excel, Tableau, Power BI, Statistics",
            "preferred_skills": "Pandas, Data Warehousing, Snowflake",
            "job_desc": "Transform data streams into actionable executive dashboards and KPI reporting metrics.",
            "responsibilities": "Write optimized SQL queries and stored procedures across massive datasets\nBuild intuitive interactive dashboards in Tableau and Power BI\nAutomate weekly and monthly business KPI reports\nCollaborate with marketing and sales leaders to track customer funnels",
            "qualifications": "Expertise in SQL joins, window functions, and aggregations\nProficiency in Excel (VLOOKUP, Pivot Tables, Macros)\nAnalytical thinking and ability to derive stories from numbers",
            "benefits": "Flexible work timings\nAnnual performance incentives\nHealth insurance",
            "deadline": "2026-10-28"
        },
        {
            "company": "Aether Dynamics",
            "title": "AI Research Associate",
            "category": "Artificial Intelligence",
            "job_type": "Full Time",
            "location": "Bengaluru, Karnataka",
            "city": "Bengaluru", "state": "Karnataka", "country": "India",
            "work_mode": "On-site",
            "salary_min": 1300000, "salary_max": 2100000, "currency": "INR",
            "min_experience": 0.0, "max_experience": 2.0, "degree_req": "B.Tech / M.Tech in Computer Science / AI",
            "required_skills": "Python, Generative AI, PyTorch, Transformers, LLMs, Mathematics",
            "preferred_skills": "LangChain, Vector Databases, OpenCV, CUDA",
            "job_desc": "Research and prototype cutting-edge Generative AI applications, multimodal systems, and agentic workflows.",
            "responsibilities": "Benchmark open-source foundational models and fine-tune for domain tasks\nImplement retrieval-augmented generation (RAG) pipelines\nOptimize model inference latency on GPU hardware\nDocument research experiments and author technical whitepapers",
            "qualifications": "Strong mathematical intuition in linear algebra and calculus\nHands-on experience with Hugging Face Transformers and PyTorch\nCuriosity to explore the bleeding edge of AI",
            "benefits": "Access to dedicated high-end GPU clusters (H100 / A100)\nConference travel sponsorship (NeurIPS, CVPR)\nGenerous equity grant",
            "deadline": "2026-12-01"
        }
    ]

    for j_data in jobs_data:
        comp = comp_map.get(j_data["company"])
        if not comp:
            continue
        existing_job = db.query(Job).filter(
            Job.title == j_data["title"], Job.company_id == comp.id
        ).first()
        if not existing_job:
            job = Job(
                company_id=comp.id,
                title=j_data["title"],
                category=j_data["category"],
                job_type=j_data["job_type"],
                location=j_data["location"],
                city=j_data["city"],
                state=j_data["state"],
                country=j_data["country"],
                work_mode=j_data["work_mode"],
                salary_min=j_data["salary_min"],
                salary_max=j_data["salary_max"],
                currency=j_data["currency"],
                min_experience=j_data["min_experience"],
                max_experience=j_data["max_experience"],
                degree_req=j_data["degree_req"],
                required_skills=j_data["required_skills"],
                preferred_skills=j_data["preferred_skills"],
                job_desc=j_data["job_desc"],
                responsibilities=j_data["responsibilities"],
                qualifications=j_data["qualifications"],
                benefits=j_data["benefits"],
                application_url="",
                source_type="admin",
                status="Active",
                is_verified=True,
                view_count=12,
                deadline=j_data["deadline"]
            )
            db.add(job)
    db.commit()
    print("Seeded rich Job Listings")

    # 5. Create Admin & Jaimin user
    admin = db.query(User).filter(User.email == "admin@aicareerguide.com").first()
    if not admin:
        admin = User(
            email="admin@aicareerguide.com", password_hash=hash_password("admin123"),
            full_name="System Administrator", role="admin", user_type="Experienced"
        )
        db.add(admin)
        db.commit()
        db.refresh(admin)

    jaimin = db.query(User).filter(User.email == "jaimin@example.com").first()
    if not jaimin:
        jaimin = User(
            email="jaimin@example.com", password_hash=hash_password("user123"),
            full_name="Jaimin Patel", role="user", user_type="Fresher"
        )
        db.add(jaimin)
        db.commit()
        db.refresh(jaimin)
        
        prof = Profile(
            user_id=jaimin.id, phone="+91 98765 43210", location="Bengaluru, Karnataka",
            degree="B.Tech Computer Science & Engineering", branch="Computer Science", university="National Institute of Technology",
            grad_year=2025, cgpa="8.9 / 10", experience_level="Fresher", target_role="Machine Learning Engineer",
            interests=json.dumps(["Machine Learning", "Software Development", "Artificial Intelligence", "Backend Development"]),
            bio="Motivated Computer Science graduate passionate about machine learning, scalable backend services, and predictive AI systems."
        )
        db.add(prof)
        
        sample_skills = ["Python", "SQL", "Flask", "Machine Learning", "Scikit-Learn", "Git", "Docker", "FastAPI"]
        for s in sample_skills:
            db.add(UserSkill(user_id=jaimin.id, skill_name=s, proficiency="Intermediate"))
            
        p1 = Project(
            user_id=jaimin.id, title="AI Career Recommendation Engine",
            description="Built an explainable multi-factor career compatibility engine using Scikit-Learn TF-IDF and Cosine similarity.",
            technologies="Python, Scikit-Learn, FastAPI, React, SQLite", github_url="https://github.com/jaimin/ai-career-guide"
        )
        p2 = Project(
            user_id=jaimin.id, title="Predictive Customer Churn Model",
            description="Trained a Random Forest classifier predicting customer attrition with 89% precision and deployed it as a REST API.",
            technologies="Python, Pandas, Scikit-Learn, Docker", github_url="https://github.com/jaimin/churn-prediction"
        )
        db.add(p1)
        db.add(p2)
        db.commit()

    # 6. Seed Applications in different Kanban stages for Jaimin
    all_jobs = db.query(Job).all()
    if jaimin and all_jobs:
        existing_apps = db.query(Application).filter(Application.user_id == jaimin.id).all()
        if not existing_apps and len(all_jobs) >= 4:
            apps_to_seed = [
                {
                    "job": all_jobs[0],
                    "status": "Interview",
                    "cover_letter": "I have hands-on experience training predictive ML models in Python and Scikit-Learn.",
                    "next_step": "Technical Round 2: System Design & Live Coding on Thursday 3 PM",
                    "notes": "Reviewed ML fundamentals, need to brush up on Docker containerization questions."
                },
                {
                    "job": all_jobs[1],
                    "status": "Assessment",
                    "cover_letter": "Excited about building high-performance FastAPI backends and optimizing PostgreSQL queries.",
                    "next_step": "Complete HackerRank coding test before Sunday evening",
                    "notes": "Test consists of 2 SQL queries and 1 FastAPI microservice debugging task."
                },
                {
                    "job": all_jobs[2],
                    "status": "Applied",
                    "cover_letter": "Strong statistical background and eagerness to derive business value from raw datasets.",
                    "next_step": "HR resume screening in progress",
                    "notes": "Applied via referral link on LinkedIn."
                },
                {
                    "job": all_jobs[3] if len(all_jobs) > 3 else all_jobs[0],
                    "status": "Saved",
                    "cover_letter": "",
                    "next_step": "Prepare portfolio links before submitting application",
                    "notes": "Remote position offering great flexibility."
                }
            ]
            for ap in apps_to_seed:
                db.add(Application(
                    user_id=jaimin.id,
                    job_id=ap["job"].id,
                    status=ap["status"],
                    cover_letter=ap["cover_letter"],
                    next_step=ap["next_step"],
                    notes=ap["notes"]
                ))
            db.commit()
            print("Seeded sample Applications for Jaimin in Kanban stages")

        # 7. Seed Job Alerts for Jaimin
        existing_alerts = db.query(JobAlert).filter(JobAlert.user_id == jaimin.id).all()
        if not existing_alerts:
            db.add(JobAlert(
                user_id=jaimin.id,
                keywords="Machine Learning, Python",
                location="Bengaluru",
                job_type="Full Time",
                work_mode="Hybrid",
                min_salary=1200000,
                frequency="Daily"
            ))
            db.add(JobAlert(
                user_id=jaimin.id,
                keywords="Python Backend, FastAPI",
                location="Remote",
                job_type="Full Time",
                work_mode="Remote",
                min_salary=1000000,
                frequency="Weekly"
            ))
            db.commit()
            print("Seeded sample Job Alerts for Jaimin")

        # 8. Seed Saved Jobs for Jaimin
        existing_saved = db.query(SavedJob).filter(SavedJob.user_id == jaimin.id).all()
        if not existing_saved and len(all_jobs) >= 2:
            db.add(SavedJob(user_id=jaimin.id, job_id=all_jobs[0].id))
            db.add(SavedJob(user_id=jaimin.id, job_id=all_jobs[1].id))
            db.commit()
            print("Seeded Saved Jobs for Jaimin")

    # 9. Seed Comprehensive Interview Questions
    interview_q_data = [
        {
            "target_role": "Machine Learning Engineer",
            "category": "Technical",
            "question": "What is the difference between Precision and Recall, and how do you choose which to optimize in a fraud detection model?",
            "sample_answer": "Precision measures the proportion of true positives among all predicted positive cases (TP / (TP + FP)), while Recall measures the proportion of actual positives correctly identified (TP / (TP + FN)). In fraud detection, missing a fraudulent transaction (False Negative) is significantly more catastrophic than falsely flagging a legitimate one (False Positive). Therefore, we prioritize high Recall while maintaining an acceptable Precision threshold, often using the F2-score or precision-recall AUC curves to balance trade-offs.",
            "key_points": "TP, FP, FN formulas; Cost of False Negatives vs False Positives; PR-AUC vs ROC-AUC; Threshold tuning."
        },
        {
            "target_role": "Machine Learning Engineer",
            "category": "Technical",
            "question": "Explain the Bias-Variance tradeoff and techniques you use to prevent overfitting.",
            "sample_answer": "The Bias-Variance tradeoff represents the tension between error from erroneous assumptions (Bias/Underfitting) and sensitivity to small fluctuations in training data (Variance/Overfitting). To prevent overfitting, we employ: 1) L1 (Lasso) and L2 (Ridge) regularization, 2) K-Fold Cross-Validation, 3) Pruning or tree depth limits in ensemble trees like Random Forest or XGBoost, 4) Dropout in neural networks, and 5) Expanding training data through data augmentation.",
            "key_points": "High bias = underfitting, high variance = overfitting; L1/L2 penalties; K-fold CV; Early stopping; Dropout."
        },
        {
            "target_role": "Machine Learning Engineer",
            "category": "Role-specific",
            "question": "How do you detect and mitigate Data Drift or Concept Drift in production ML models?",
            "sample_answer": "Data drift occurs when the input distribution P(X) changes over time, while concept drift occurs when the underlying relationship between inputs and targets P(Y|X) shifts. We monitor drift using statistical tests such as Kolmogorov-Smirnov (KS) tests for continuous features and Population Stability Index (PSI) or Chi-Square tests for categorical features. When drift exceeds established thresholds, automated alerts trigger retraining pipelines with recent representative data.",
            "key_points": "Difference between covariate shift (data drift) and concept drift; KS-test & PSI metrics; Automated retraining triggers; Shadow model deployment."
        },
        {
            "target_role": "Backend Developer",
            "category": "Technical",
            "question": "How does database indexing work, and what are the trade-offs of adding multiple indexes to a PostgreSQL table?",
            "sample_answer": "In relational databases like PostgreSQL, B-Tree indexes provide logarithmic O(log N) search and sorting efficiency instead of full sequential table scans O(N). The trade-offs include: 1) Additional disk storage overhead, and 2) Write amplification: every INSERT, UPDATE, or DELETE operation must synchronously update both the underlying table heap and every associated index, which degrades write throughput on high-write systems.",
            "key_points": "B-Tree vs Sequential Scan; O(log N) read speed; Write amplification on INSERT/UPDATE/DELETE; Disk space consumption."
        },
        {
            "target_role": "Backend Developer",
            "category": "Role-specific",
            "question": "How do you design a robust caching layer using Redis to prevent Cache Stampede (Dog-piling)?",
            "sample_answer": "A Cache Stampede occurs when a high-traffic cached key expires, causing thousands of concurrent requests to hit the database simultaneously. To prevent this, we use: 1) Probabilistic early expiration (XFetch algorithm), 2) Mutex distributed locking so only one worker queries the database and populates Redis while others wait, and 3) Pre-warming background cron refreshers for mission-critical keys.",
            "key_points": "Cache Stampede definition; Distributed locks (Redlock); Jittered TTLs; Background key pre-warming."
        },
        {
            "target_role": "Software Developer",
            "category": "HR",
            "question": "Tell me about a challenging technical bug you encountered and how you systematically diagnosed and resolved it.",
            "sample_answer": "During our machine learning career engine development, cosine similarity matches returned identical 0% scores on valid inputs. Using a systematic scientific approach, I first isolated the input text pipeline using Python unit tests. I discovered our regex normalization was stripping hyphenated acronyms before the TF-IDF vectorizer vocabulary lookup. I created dedicated unit tests covering edge cases, updated the token pattern, and verified that cross-validation scores increased to expected 85%+ benchmarks.",
            "key_points": "STAR methodology (Situation, Task, Action, Result); Systematic isolation; Reproducible unit tests; Clear communication."
        },
        {
            "target_role": "Software Developer",
            "category": "HR",
            "question": "How do you prioritize competing deadlines when multiple critical features need to be delivered in the same sprint?",
            "sample_answer": "I prioritize using an Impact vs Urgency matrix (Eisenhower method) aligned with product business objectives. I immediately communicate transparently with the engineering manager and product owner, presenting estimated effort, potential blockers, and proposed tradeoffs. If scope reduction is necessary, I propose delivering a robust MVP for the highest-value core feature while scheduling secondary nice-to-have enhancements for subsequent iterations.",
            "key_points": "Clear communication; Impact vs Urgency prioritization; MVP scoping; No silent failures."
        }
    ]

    for q_data in interview_q_data:
        existing_q = db.query(InterviewQuestion).filter(
            InterviewQuestion.question == q_data["question"]
        ).first()
        if not existing_q:
            db.add(InterviewQuestion(
                target_role=q_data["target_role"],
                category=q_data["category"],
                question=q_data["question"],
                sample_answer=q_data["sample_answer"],
                key_points=q_data["key_points"]
            ))
    db.commit()
    print("Seeded comprehensive Interview Questions")

    db.close()
    print("AI CareerGuide database seeding completed successfully!")

if __name__ == "__main__":
    seed_database()
