import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

from docx_utils import (
    add_p, add_h1, add_h2, add_h3, add_h4,
    add_styled_table, add_callout, add_code_block, add_figure_placeholder
)

def build_chapter_4(doc):
    print("Writing Chapter 4...")
    add_h1(doc, "CHAPTER 4 – SYSTEM REQUIREMENTS STUDY")

    add_h2(doc, "4.1 User Roles & Persona Identification")
    add_p(doc, "To ensure proper access control and targeted functional capability, the AI CareerGuide platform defines four distinct user personas:", space_before=6, space_after=6)
    add_p(doc, "1. Student Persona: Enrolled undergraduate/graduate candidates seeking entry-level internships, foundational skill roadmaps, and baseline project recommendations.", space_before=3, space_after=3)
    add_p(doc, "2. Fresher Persona: Recent graduates preparing for full-time entry-level engineering roles, requiring ATS resume optimization, skill gap roadmaps, and AI mock interview practice.", space_before=3, space_after=3)
    add_p(doc, "3. Experienced Professional Persona: Career switchers or mid-level engineers looking for job recommendations aligned with advanced competencies and career comparison insights.", space_before=3, space_after=3)
    add_p(doc, "4. Administrator Persona: System managers responsible for job posting creation, skill taxonomy alias management, platform analytics monitoring, and user role configuration.", space_before=3, space_after=12)

    add_h2(doc, "4.2 Functional Requirements Specifications (FRS)")
    add_p(doc, "The functional requirements define the explicit operational behaviors of the system:", space_before=6, space_after=6)
    add_p(doc, "• FRS 1 – Authentication & RBAC: The system shall support user registration, secure login via JWT tokens, password hashing using Passlib/Bcrypt, and role-based authorization guards.", space_before=3, space_after=3)
    add_p(doc, "• FRS 2 – Profile Management: The system shall enable candidates to input degree details, branch, CGPA, target roles, experience level, biographical summary, and specific skills.", space_before=3, space_after=3)
    add_p(doc, "• FRS 3 – Multi-Factor Job Recommendation: The system shall calculate job compatibility scores using a 6-factor algorithm (Skill 40%, Education 15%, Experience 15%, Project 10%, Interest 10%, Semantic 10%).", space_before=3, space_after=3)
    add_p(doc, "• FRS 4 – Explainable AI Breakdown: The system shall return visual sub-scores and human-readable explanations detailing matching and missing skills for each recommendation.", space_before=3, space_after=3)
    add_p(doc, "• FRS 5 – Skill Taxonomy Normalization: The system shall automatically map skill variations (e.g., 'ReactJS', 'React.js') to standardized canonical names ('React').", space_before=3, space_after=3)
    add_p(doc, "• FRS 6 – Resume ATS Analysis: The system shall parse uploaded PDF/DOCX resumes, extract technical skills, evaluate keyword density against target roles, compute ATS compatibility scores, and generate bullet point improvement suggestions.", space_before=3, space_after=3)
    add_p(doc, "• FRS 7 – Adaptive Career Roadmap: The system shall generate prerequisite-ordered learning stages (Fundamentals, Core, Frameworks, Advanced, Projects) while skipping mastered competencies.", space_before=3, space_after=3)
    add_p(doc, "• FRS 8 – AI Mock Interview: The system shall serve role-specific technical and HR interview questions, accept user text responses, submit them to the xAI Grok API, and display scores with improved model answers.", space_before=3, space_after=3)
    add_p(doc, "• FRS 9 – Contextual AI Chatbot: The system shall provide a floating conversational assistant powered by xAI Grok that responds using the user's specific skills, target role, and readiness metrics.", space_before=3, space_after=3)
    add_p(doc, "• FRS 10 – Admin Management: The system shall provide administrative views for job posting creation, skill taxonomy maintenance, and system usage analytics.", space_before=3, space_after=12)

    add_h2(doc, "4.3 Non-Functional Requirements Specifications (NFRS)")
    add_p(doc, "• NFRS 1 – Performance & Latency: Recommendation calculation and explainability breakdown shall return within 500 milliseconds for database queries up to 1,000 active listings.", space_before=3, space_after=3)
    add_p(doc, "• NFRS 2 – Reliability & Availability: System architecture shall maintain fault isolation; external LLM API outages must be handled gracefully without crashing core recommendation features.", space_before=3, space_after=3)
    add_p(doc, "• NFRS 3 – Scalability: Database ORM schemas shall be PostgreSQL-ready, supporting effortless migration from SQLite to enterprise relational databases.", space_before=3, space_after=3)
    add_p(doc, "• NFRS 4 – Usability & Responsiveness: UI components must render seamlessly across desktop and mobile browsers using responsive Tailwind CSS layouts.", space_before=3, space_after=3)
    add_p(doc, "• NFRS 5 – Security & Privacy: Passwords must be hashed prior to storage; API keys must remain strictly on the backend server.", space_before=3, space_after=12)

    add_h2(doc, "4.4 Hardware Requirements (Server & Client)")
    add_p(doc, "Table 4.1 outlines the hardware specifications required for development, testing, and production deployment.", space_before=6, space_after=6)

    table_4_1_headers = ["Resource Category", "Server-Side Minimum", "Server-Side Recommended", "Client-Side Minimum"]
    table_4_1_rows = [
        ["Processor (CPU)", "Dual-Core 2.0 GHz", "Quad-Core 3.0 GHz+", "Single-Core 1.5 GHz"],
        ["System Memory (RAM)", "2 GB RAM", "8 GB RAM", "1 GB RAM"],
        ["Disk Storage", "5 GB available SSD", "20 GB available NVMe SSD", "500 MB available browser cache"],
        ["Network Bandwidth", "10 Mbps continuous", "100 Mbps broadband", "1 Mbps broadband"]
    ]
    add_styled_table(doc, table_4_1_headers, table_4_1_rows, [1.8, 1.6, 1.8, 1.8])

    add_h2(doc, "4.5 Software Requirements & Development Tooling")
    add_p(doc, "Table 4.2 lists the operational software environment and runtime dependencies.", space_before=6, space_after=6)

    table_4_2_headers = ["Software Layer", "Technology / Framework", "Version", "Role / Function"]
    table_4_2_rows = [
        ["Operating System", "Windows 11 / Linux Ubuntu", "22.04 LTS", "Primary host & execution platform"],
        ["Backend Language", "Python", "3.10+", "Core backend execution runtime"],
        ["Web Framework", "FastAPI", "0.100+", "ASGI REST API server framework"],
        ["ORM Engine", "SQLAlchemy", "2.0+", "Relational database mapping engine"],
        ["Database Engine", "SQLite (PostgreSQL-ready)", "3.38+", "Relational data persistence storage"],
        ["ML & Vectorization", "scikit-learn", "1.3+", "TF-IDF vectorizer & Cosine similarity"],
        ["Frontend UI Framework", "React / Vite", "18.2 / 4.4", "Single Page Application client engine"],
        ["Styling Framework", "Tailwind CSS", "3.3+", "Utility-first CSS styling design system"],
        ["External AI API", "xAI Grok API", "v1 REST", "Generative chat & mock interview LLM"]
    ]
    add_styled_table(doc, table_4_2_headers, table_4_2_rows, [1.5, 1.8, 1.0, 2.7])

    add_h2(doc, "4.6 System Constraints & Boundary Definitions")
    add_p(doc, "Development constraints include maintaining local execution compatibility without mandatory external cloud infrastructure, enforcing Pydantic type safety across API boundaries, and protecting third-party LLM API credentials from public exposure.", space_before=6, space_after=12)

    doc.add_page_break()

def build_chapter_5(doc):
    print("Writing Chapter 5...")
    add_h1(doc, "CHAPTER 5 – SYSTEM ANALYSIS & FEASIBILITY STUDY")

    add_h2(doc, "5.1 Study of Current System Workflow")
    add_p(doc, "In traditional career recruitment workflows, candidates manually search job portals using simple keyword queries. Resumes are uploaded in PDF format and processed by recruiters using legacy Applicant Tracking Systems (ATS) that rely on keyword frequency counts. Candidates receive no feedback regarding why their application failed or which skills require enhancement.", space_before=6, space_after=12)

    add_h2(doc, "5.2 Operational Weaknesses in Traditional Systems")
    add_p(doc, "Primary weaknesses of legacy systems include:", space_before=6, space_after=6)
    add_p(doc, "1. Inability to normalize skill synonyms (e.g., treating 'Python 3' and 'Python' as unrelated terms).", space_before=3, space_after=3)
    add_p(doc, "2. Lack of explainability regarding job match percentages.", space_before=3, space_after=3)
    add_p(doc, "3. Absence of dynamic skill-gap roadmaps customized to candidate progress.", space_before=3, space_after=3)
    add_p(doc, "4. Disconnected learning, resume editing, and interview preparation experiences.", space_before=3, space_after=12)

    add_h2(doc, "5.3 Requirement Analysis & Engineering")
    add_p(doc, "Requirement analysis involved translating user needs into formal engineering specifications. Functional modules were divided into backend services (auth, recommendation, taxonomy, parser, roadmaps) and frontend user components (dashboard, marketplace, ATS workspace, interview studio, chatbot).", space_before=6, space_after=12)

    add_h2(doc, "5.4 Feasibility Study Analysis")
    add_p(doc, "A comprehensive feasibility study evaluated the technical, operational, economic, and schedule viability of the proposed platform. Table 5.1 summarizes the findings.", space_before=6, space_after=6)

    table_5_1_headers = ["Feasibility Area", "Evaluation Criteria", "Analysis & Justification", "Feasibility Status"]
    table_5_1_rows = [
        ["Technical Feasibility", "Availability of frameworks & hardware", "Python 3.10, FastAPI, React, and scikit-learn provide proven, mature ecosystems.", "Highly Feasible"],
        ["Operational Feasibility", "User adoption & administrative usability", "Intuitive dashboard graphics (Recharts) and transparent match explanations drive high usability.", "Highly Feasible"],
        ["Economic Feasibility", "Development cost & resource constraints", "Built entirely using open-source technologies; external xAI Grok API usage managed via lightweight REST requests.", "Highly Feasible"],
        ["Schedule Feasibility", "Timeline completion within 10 weeks", "Structured Agile sprints ensured all core deliverables were completed on schedule.", "Highly Feasible"]
    ]
    add_styled_table(doc, table_5_1_headers, table_5_1_rows, [1.4, 1.8, 2.6, 1.2])

    add_h2(doc, "5.5 Architectural Trade-off Analysis")
    add_p(doc, "Key architectural decisions included selecting FastAPI over Django (for lower latency and native asynchronous capabilities), choosing React with Vite over Server-Side Rendering (for faster dynamic UI updates), and selecting TF-IDF vectorization over heavy self-hosted transformer models (for lightweight execution without dedicated GPU hardware).", space_before=6, space_after=12)

    doc.add_page_break()

def build_chapter_6(doc):
    print("Writing Chapter 6...")
    add_h1(doc, "CHAPTER 6 – SYSTEM DESIGN & ARCHITECTURE")

    add_h2(doc, "6.1 High-Level System Architecture & Folder Layout")
    add_p(doc, "The AI CareerGuide system follows a decoupled multi-tier architecture comprising a FastAPI REST backend, a scikit-learn ML recommendation engine, a standardized skill taxonomy module, and a React SPA frontend. The implemented folder layout is structured as follows:", space_before=6, space_after=6)

    code_folder_layout = """ai-careerguide/
├── backend/
│   ├── app/
│   │   ├── main.py              # FastAPI application entry point & CORS configuration
│   │   ├── config.py            # Environment variables & configuration settings
│   │   ├── database.py          # SQLAlchemy engine, SessionLocal & Base declaration
│   │   ├── models.py            # SQLAlchemy database ORM models
│   │   ├── schemas.py           # Pydantic v2 schemas for data validation
│   │   ├── routes/              # FastAPI REST endpoint routers
│   │   │   ├── auth.py          # Authentication (login, register)
│   │   │   ├── profile.py       # Candidate profile CRUD operations
│   │   │   ├── jobs.py          # Job listing management & search
│   │   │   ├── recommendations.py # Job recommendation & breakdown endpoints
│   │   │   ├── skills.py        # Skill taxonomy & user skills management
│   │   │   ├── resume.py        # Resume ATS upload, parsing & optimization
│   │   │   ├── career.py        # Career path comparison router
│   │   │   ├── projects.py      # Portfolio project recommendations
│   │   │   ├── interview.py     # AI Mock interview Q&A evaluation
│   │   │   ├── chat.py          # Contextual career chatbot endpoint
│   │   │   └── admin.py        # Administrative job & taxonomy management
│   │   └── services/            # Business logic services
│   │       ├── auth_service.py  # Password hashing & JWT generation
│   │       ├── parser_service.py# PDF & DOCX text extraction service
│   │       └── ai_service.py    # xAI Grok API integration service
│   └── seed_data.py             # Database seed script for initial testing
├── ml/
│   ├── taxonomy.py              # Skill taxonomy normalization & alias map
│   ├── recommender.py           # 6-factor recommendation scoring engine
│   ├── roadmap.py               # Adaptive career roadmap generator
│   └── ats_scorer.py            # ATS score calculator & bullet point advisor
├── frontend/
│   ├── src/
│   │   ├── components/          # Reusable UI components (Navbar, Modal, Cards)
│   │   ├── pages/               # Application page views (Dashboard, Marketplace, etc.)
│   │   ├── context/             # AuthContext state management
│   │   ├── services/            # Axios API client services
│   │   ├── App.jsx              # Main App router component
│   │   └── main.jsx             # React DOM root entry point
│   ├── index.html               # Main HTML document template
│   ├── vite.config.js           # Vite development server & build setup
│   └── tailwind.config.js       # Tailwind CSS design system configuration
└── README.md                    # Project documentation & execution guide"""
    add_code_block(doc, code_folder_layout, "Implemented Directory Structure Layout")

    add_figure_placeholder(doc, "6.1", "High-Level Multi-Tier Modular System Architecture", None, "Multi-Tier System Architecture Diagram")

    add_h2(doc, "6.2 Architectural Component Specifications")
    add_p(doc, "The backend communicates with the database layer using SQLAlchemy ORM abstractions, while frontend clients consume JSON REST endpoints over HTTP.", space_before=6, space_after=6)
    add_figure_placeholder(doc, "6.2", "End-to-End System Information Processing Flow", None, "System Information Flow Diagram")

    add_h2(doc, "6.3 Database Design & Relational ER Specifications")
    add_p(doc, "The database schema enforces 3rd Normal Form (3NF) relational integrity across user accounts, career profiles, job listings, skill taxonomies, and user interaction logs. Figure 6.3 illustrates the Entity-Relationship (ER) diagram.", space_before=6, space_after=6)
    add_figure_placeholder(doc, "6.3", "Database Entity-Relationship (ER) Diagram", None, "Database ER Diagram")

    add_h3(doc, "6.3.1 Entity Schemas & Mappings")
    add_p(doc, "Tables 6.1 to 6.6 document the primary database entity schemas.", space_before=6, space_after=6)

    # Table 6.1: Users Entity
    t6_1_headers = ["Field Name", "Data Type", "Constraints", "Description"]
    t6_1_rows = [
        ["id", "Integer", "Primary Key, Autoincrement", "Unique user identifier"],
        ["email", "String(255)", "Unique, Not Null, Index", "User login email address"],
        ["password_hash", "String(255)", "Not Null", "Bcrypt hashed user password"],
        ["full_name", "String(255)", "Not Null", "Full legal candidate name"],
        ["role", "String(50)", "Not Null, Default: 'student'", "User role (student, fresher, experienced, admin)"],
        ["created_at", "DateTime", "Default: utcnow", "Account creation timestamp"]
    ]
    add_styled_table(doc, t6_1_headers, t6_1_rows, [1.5, 1.2, 1.8, 2.5])

    # Table 6.2: Profiles Entity
    t6_2_headers = ["Field Name", "Data Type", "Constraints", "Description"]
    t6_2_rows = [
        ["id", "Integer", "Primary Key, Autoincrement", "Unique profile record identifier"],
        ["user_id", "Integer", "Foreign Key (users.id), Unique", "Associated user account reference"],
        ["location", "String(255)", "Nullable", "Candidate current city / country"],
        ["phone", "String(50)", "Nullable", "Contact phone number"],
        ["degree", "String(255)", "Nullable", "Academic degree (e.g., B.Tech, M.Tech, BCA)"],
        ["branch", "String(255)", "Nullable", "Academic discipline (e.g., Computer Engineering)"],
        ["university", "String(255)", "Nullable", "Educational institution name"],
        ["graduation_year", "Integer", "Nullable", "Year of degree completion"],
        ["cgpa", "Float", "Nullable", "Academic Cumulative Grade Point Average"],
        ["target_role", "String(255)", "Nullable", "Desired career role title"],
        ["experience_level", "String(50)", "Nullable", "Level (entry, mid, senior)"],
        ["bio", "Text", "Nullable", "Candidate summary biography"]
    ]
    add_styled_table(doc, t6_2_headers, t6_2_rows, [1.5, 1.2, 1.8, 2.5])

    # Table 6.3: Skills & User Skills Entities
    t6_3_headers = ["Entity / Field", "Data Type", "Constraints", "Description"]
    t6_3_rows = [
        ["skills.id", "Integer", "Primary Key, Autoincrement", "Unique skill identifier"],
        ["skills.name", "String(100)", "Unique, Not Null", "Standardized canonical skill name"],
        ["skills.category", "String(100)", "Nullable", "Skill domain category (Frontend, AI, DB)"],
        ["user_skills.id", "Integer", "Primary Key, Autoincrement", "User skill association record ID"],
        ["user_skills.user_id", "Integer", "Foreign Key (users.id)", "Associated user reference"],
        ["user_skills.skill_id", "Integer", "Foreign Key (skills.id)", "Associated skill reference"],
        ["user_skills.proficiency", "String(50)", "Default: 'Intermediate'", "Proficiency rating (Beginner, Intermediate, Advanced)"]
    ]
    add_styled_table(doc, t6_3_headers, t6_3_rows, [1.8, 1.2, 1.8, 2.2])

    # Table 6.4: Jobs & Companies Entities
    t6_4_headers = ["Entity / Field", "Data Type", "Constraints", "Description"]
    t6_4_rows = [
        ["companies.id", "Integer", "Primary Key", "Unique company record ID"],
        ["companies.name", "String(255)", "Not Null", "Hiring organization name"],
        ["jobs.id", "Integer", "Primary Key", "Unique job listing record ID"],
        ["jobs.company_id", "Integer", "Foreign Key (companies.id)", "Hiring company reference"],
        ["jobs.title", "String(255)", "Not Null", "Job position title"],
        ["jobs.description", "Text", "Not Null", "Full job text description"],
        ["jobs.min_experience", "Integer", "Default: 0", "Minimum required experience years"],
        ["jobs.location", "String(255)", "Not Null", "Job location"],
        ["jobs.work_mode", "String(50)", "Default: 'Hybrid'", "Work arrangement (Remote, Onsite, Hybrid)"],
        ["job_skills.is_required", "Boolean", "Default: True", "Flag indicating mandatory vs preferred skill"]
    ]
    add_styled_table(doc, t6_4_headers, t6_4_rows, [1.8, 1.2, 1.8, 2.2])

    # Table 6.5: Projects & Experiences Entities
    t6_5_headers = ["Entity / Field", "Data Type", "Constraints", "Description"]
    t6_5_rows = [
        ["projects.id", "Integer", "Primary Key", "Unique candidate project record ID"],
        ["projects.user_id", "Integer", "Foreign Key (users.id)", "Associated user reference"],
        ["projects.title", "String(255)", "Not Null", "Portfolio project title"],
        ["projects.technologies", "String(500)", "Nullable", "Comma-separated project technologies"],
        ["experiences.id", "Integer", "Primary Key", "Candidate work experience record ID"],
        ["experiences.company", "String(255)", "Not Null", "Previous employer name"],
        ["experiences.duration", "String(100)", "Nullable", "Employment duration period"]
    ]
    add_styled_table(doc, t6_5_headers, t6_5_rows, [1.8, 1.2, 1.8, 2.2])

    # Table 6.6: User Interactions & Progress Entities
    t6_6_headers = ["Entity / Field", "Data Type", "Constraints", "Description"]
    t6_6_rows = [
        ["applications.id", "Integer", "Primary Key", "Job application record ID"],
        ["applications.user_id", "Integer", "Foreign Key (users.id)", "Applicant reference"],
        ["applications.job_id", "Integer", "Foreign Key (jobs.id)", "Applied job reference"],
        ["applications.status", "String(50)", "Default: 'Applied'", "Application tracking state"],
        ["saved_jobs.id", "Integer", "Primary Key", "Saved job record ID"],
        ["user_progress.id", "Integer", "Primary Key", "Roadmap skill progress record ID"],
        ["chat_messages.id", "Integer", "Primary Key", "Chatbot conversation history ID"]
    ]
    add_styled_table(doc, t6_6_headers, t6_6_rows, [1.8, 1.2, 1.8, 2.2])

    add_h2(doc, "6.4 Data Flow Diagrams (DFDs)")
    add_p(doc, "Data Flow Diagrams (DFDs) model the flow of information across external actors, processing nodes, and data repositories.", space_before=6, space_after=6)
    add_figure_placeholder(doc, "6.4", "Level-0 Context Data Flow Diagram (DFD)", None, "Level-0 Context DFD")
    add_figure_placeholder(doc, "6.5", "Level-1 Core System Data Flow Diagram (DFD)", None, "Level-1 Core DFD")
    add_figure_placeholder(doc, "6.6", "Level-2 DFD – Multi-Factor AI Job Recommendation Pipeline", None, "Level-2 Recommendation DFD")
    add_figure_placeholder(doc, "6.7", "Level-2 DFD – Resume ATS Extraction & Analysis Workflow", None, "Level-2 Resume ATS DFD")
    add_figure_placeholder(doc, "6.8", "Level-2 DFD – Adaptive Career Roadmap Skill Gap Generator", None, "Level-2 Adaptive Roadmap DFD")

    add_h2(doc, "6.5 Unified Modeling Language (UML) Diagrams")
    add_p(doc, "UML models illustrate structural and behavioral aspects of the platform.", space_before=6, space_after=6)
    add_figure_placeholder(doc, "6.9", "UML System Use Case Diagram", None, "System Use Case Diagram")
    add_figure_placeholder(doc, "6.10", "UML Class Diagram for Backend Domain Models", None, "UML Class Diagram")
    add_figure_placeholder(doc, "6.11", "Sequence Diagram – User Registration & Profile Setup", None, "Sequence Diagram Registration")
    add_figure_placeholder(doc, "6.12", "Sequence Diagram – Job Recommendation & Breakdown Retrieval", None, "Sequence Diagram Recommendation")
    add_figure_placeholder(doc, "6.13", "Sequence Diagram – Resume Parsing & ATS Optimization", None, "Sequence Diagram ATS")
    add_figure_placeholder(doc, "6.14", "Sequence Diagram – Contextual Chatbot & xAI Grok API Flow", None, "Sequence Diagram Chatbot")
    add_figure_placeholder(doc, "6.15", "UML Activity Diagram – AI Recommendation Calculation Workflow", None, "Activity Diagram Recommendation")
    add_figure_placeholder(doc, "6.16", "UML State Machine Diagram – Job Application Lifecycle", None, "State Machine Diagram Application")

    add_h2(doc, "6.6 API Architecture & Interface Specifications")
    add_p(doc, "The backend exposes structured RESTful API endpoints mapped via FastAPI routers. Table 6.7 outlines the core interface endpoints.", space_before=6, space_after=6)

    t6_7_headers = ["HTTP Method", "API Route Endpoint", "Auth Guard", "Function / Description"]
    t6_7_rows = [
        ["POST", "/api/auth/register", "Public", "Registers new candidate or admin account"],
        ["POST", "/api/auth/login", "Public", "Authenticates user and issues JWT bearer token"],
        ["GET / PUT", "/api/profile/me", "JWT Bearer", "Retrieves or updates current candidate profile"],
        ["GET", "/api/jobs/", "Public", "Fetches job listings with search & filter options"],
        ["GET", "/api/recommendations/", "JWT Bearer", "Generates 6-factor job recommendations with breakdown"],
        ["POST", "/api/resume/upload", "JWT Bearer", "Parses uploaded resume (PDF/DOCX) & extracts skills"],
        ["POST", "/api/resume/ats-score", "JWT Bearer", "Computes ATS match score & bullet recommendations"],
        ["GET", "/api/career/roadmap", "JWT Bearer", "Generates adaptive skill gap roadmap stages"],
        ["POST", "/api/interview/evaluate", "JWT Bearer", "Submits answer to xAI Grok API for scoring"],
        ["POST", "/api/chat/message", "JWT Bearer", "Proxy request to xAI Grok API for contextual career advice"],
        ["POST", "/api/admin/jobs", "Admin Only", "Creates new job posting listing"]
    ]
    add_styled_table(doc, t6_7_headers, t6_7_rows, [1.2, 2.2, 1.2, 2.4])

    add_h2(doc, "6.7 Security Architecture & Threat Modeling")
    add_p(doc, "Security measures include JWT token verification, password hashing, input validation via Pydantic v2, SQL injection prevention through SQLAlchemy parameter binding, CORS domain isolation, and secure environment variable isolation for external API credentials.", space_before=6, space_after=12)

    add_figure_placeholder(doc, "6.17", "Production Deployment Architecture Diagram", None, "Production Deployment Architecture")

    doc.add_page_break()
