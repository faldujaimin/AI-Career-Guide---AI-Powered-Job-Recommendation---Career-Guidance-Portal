import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

from docx_utils import (
    add_p, add_h1, add_h2, add_h3, add_h4,
    add_styled_table, add_callout, add_code_block, add_figure_placeholder
)

def build_chapter_1(doc):
    print("Writing Chapter 1...")
    add_h1(doc, "CHAPTER 1 – INTRODUCTION")
    
    add_h2(doc, "1.1 Background & Domain Context")
    add_p(doc, "The global labor market is currently undergoing a profound structural transformation driven by rapid technological advancements, shifting industry demands, and the continuous emergence of specialized tech roles. Higher education graduates, fresh engineers, and job seekers face an increasingly complex hiring landscape. Despite the proliferation of digital job portals and professional networking platforms, candidate onboarding and job discovery remain significantly inefficient.", space_before=6, space_after=6)
    add_p(doc, "Traditional job portals function primarily as static databases that store job postings and resume documents. These legacy systems rely heavily on exact keyword searches (such as matching 'Python' to 'Python Developer'). Consequently, candidates who possess relevant conceptual knowledge or equivalent skill sets under alternative nomenclature (e.g., 'Data Science', 'Machine Learning', or 'PyTorch') are frequently overlooked by automated applicant tracking systems (ATS). Furthermore, candidates receive virtually no feedback regarding why a particular application was rejected, what specific technical skills they lack, or how they can bridge their career gap to achieve job readiness.", space_before=6, space_after=6)
    add_p(doc, "To resolve these challenges, modern career guidance portals must evolve from passive job bulletin boards into intelligent, adaptive, and explainable career advisement engines. AI CareerGuide – AI-Powered Job Recommendation & Career Guidance Portal represents a comprehensive engineering initiative designed to address this paradigm shift by integrating multi-factor machine learning recommendations, explainable AI breakdown metrics, adaptive learning roadmaps, resume ATS optimization, and generative conversational advisement into a unified web application.", space_before=6, space_after=12)

    add_h2(doc, "1.2 Problem Statement & Current Challenges")
    add_p(doc, "The primary problem addressed by this project is the widespread mismatch between graduate capabilities and dynamic industry job requirements, compounded by opaque recruitment algorithms and fragmented learning paths. Specific operational challenges identified in contemporary hiring ecosystems include:", space_before=6, space_after=6)
    
    add_p(doc, "1. Information Asymmetry and Opaque Screening: Traditional hiring software screens candidates using black-box filters, offering candidates no quantitative breakdown of their compatibility or specific feedback on missing qualifications.", space_before=3, space_after=3)
    add_p(doc, "2. Keyword Fragmentation & Absence of Skill Taxonomy: Job postings and resumes use inconsistent terminology (e.g., 'ReactJS', 'React.js', 'React Native', 'Frontend Engineer'). Without a standardized skill taxonomy, rule-based keyword matchers fail to identify relevant overlaps.", space_before=3, space_after=3)
    add_p(doc, "3. Static and Generic Learning Guidance: Most learning platforms offer static course lists that do not adapt to a candidate's existing background. A candidate who already knows Python and SQL is often forced to review basic tutorials rather than advancing directly to advanced frameworks.", space_before=3, space_after=3)
    add_p(doc, "4. Non-Actionable ATS Parsing: Commercial Applicant Tracking Systems (ATS) reject up to 75% of resumes due to layout issues or missing target keywords, without providing actionable formatting and bullet-point improvement suggestions.", space_before=3, space_after=3)
    add_p(doc, "5. Lack of Integrated Career Preparation: Candidates must navigate multiple disconnected platforms to find job recommendations, optimize resumes, practice mock interviews, and ask career-related questions.", space_before=3, space_after=12)

    add_h2(doc, "1.3 Motivation & Project Rationale")
    add_p(doc, "The motivation behind developing AI CareerGuide stems from the urgent necessity to democratize career intelligence and provide computer science and engineering graduates with transparent, data-driven tools for career advancement. By applying rigorous software engineering principles, modern RESTful API architectures, and hybrid artificial intelligence methods (combining deterministic scoring algorithms, scikit-learn NLP vectorization, and external Large Language Model APIs), this project aims to create an all-in-one platform that guides candidates from baseline skill evaluation to successful job placement.", space_before=6, space_after=12)

    add_h2(doc, "1.4 Project Objectives")
    add_p(doc, "The main objective of AI CareerGuide – AI-Powered Job Recommendation & Career Guidance Portal is to design, implement, test, and deploy a robust full-stack web portal. The specific technical objectives include:", space_before=6, space_after=6)
    
    add_p(doc, "• Objective 1: To implement a FastAPI asynchronous backend architecture capable of handling user authentication, career profile management, and multi-factor job matching.", space_before=3, space_after=3)
    add_p(doc, "• Objective 2: To develop a Multi-Factor Recommendation Engine combining skill overlap (40%), educational background (15%), experience level (15%), project portfolio matching (10%), target career interest alignment (10%), and TF-IDF / Cosine Similarity semantic matching (10%).", space_before=3, space_after=3)
    add_p(doc, "• Objective 3: To build an Explainable AI (XAI) output module that breaks down overall compatibility scores into human-readable sub-scores and explicit matching/missing skill lists.", space_before=3, space_after=3)
    add_p(doc, "• Objective 4: To implement a Skill Taxonomy Normalization Engine that maps alias skill variants (e.g., 'ReactJS', 'React.js') to canonical database terms (e.g., 'React').", space_before=3, space_after=3)
    add_p(doc, "• Objective 5: To integrate an automated Resume ATS Analyzer capable of parsing PDF/DOCX files, evaluating target role alignment, calculating ATS scores, and generating actionable bullet-point revisions.", space_before=3, space_after=3)
    add_p(doc, "• Objective 6: To construct an Adaptive Career Roadmap generator that dynamically skips mastered competencies and generates ordered skill acquisition milestones.", space_before=3, space_after=3)
    add_p(doc, "• Objective 7: To integrate external xAI Grok API services for contextual career advisement, interactive Q&A, and automated mock interview evaluation.", space_before=3, space_after=3)
    add_p(doc, "• Objective 8: To build a high-performance React single-page application (SPA) featuring visual dashboards, career path comparison matrices, and administrative management tools.", space_before=3, space_after=12)

    add_h2(doc, "1.5 Scope & Boundary Conditions")
    add_p(doc, "The scope of this project encompasses full-stack software development, machine learning pipeline integration, database design, API design, and empirical verification. The system is designed for students, fresh graduates, experienced professionals, and hiring administrators.", space_before=6, space_after=6)
    add_callout(doc, "SCOPE BOUNDARY DEFINITION: The implemented system uses SQLite as its primary embedded database for local execution, with a production-ready SQLAlchemy ORM architecture prepared for enterprise PostgreSQL migration. Semantic text similarity relies on TF-IDF vectorization and cosine similarity from scikit-learn, while generative conversational features utilize external xAI Grok API endpoints via secure backend request proxying.", "SYSTEM BOUNDARIES & ARCHITECTURAL SCOPE")

    add_h2(doc, "1.6 Existing Systems & Limitations")
    add_p(doc, "A thorough market and technical study of existing career portals (such as LinkedIn, Indeed, Glassdoor, and generic online ATS parsers) reveals significant operational shortcomings. Table 1.1 provides a detailed comparative feature evaluation.", space_before=6, space_after=6)

    table_1_1_headers = ["Feature Category", "Traditional Job Portals", "Commercial ATS Parsers", "Proposed AI CareerGuide Portal"]
    table_1_1_rows = [
        ["Job Search Method", "Keyword matching & static filters", "N/A (Resume screening only)", "Multi-factor hybrid matching & semantic search"],
        ["Recommendation Breakdown", "Opaque percentage or none", "None (Internal recruiter view)", "Explainable 6-factor sub-score breakdown"],
        ["Skill Normalization", "Primitive / Exact string match", "Regex pattern matching", "Graph alias taxonomy normalization engine"],
        ["Learning Roadmap", "Generic, static course ads", "None", "Adaptive gap-based prerequisite roadmap"],
        ["Resume Optimization", "Basic keyword density", "Paid layout format checks", "Parsed keyword comparison & bullet rewrite AI"],
        ["Career Advisement", "Generic blog articles", "None", "Contextual xAI Grok chatbot & mock interview"]
    ]
    add_styled_table(doc, table_1_1_headers, table_1_1_rows, [1.5, 1.8, 1.8, 1.9])

    add_h2(doc, "1.7 Proposed AI CareerGuide System Overview")
    add_p(doc, "The proposed AI CareerGuide platform unifies candidate profile management, intelligent matching algorithms, automated resume optimization, interactive career navigation, and conversational AI into a single multi-tier architecture. Figure 1.1 illustrates the conceptual architectural layout of the platform.", space_before=6, space_after=6)

    ascii_fig_1_1 = """
+-----------------------------------------------------------------------------------+
|                            REACT FRONTEND (Vite / Tailwind)                       |
|  [ Dashboard ]  [ Job Marketplace ]  [ ATS Resume ]  [ Roadmap ]  [ AI Chatbot ]  |
+------------------------------------------+----------------------------------------+
                                           | HTTP REST / JSON API
+------------------------------------------v----------------------------------------+
|                            FASTAPI BACKEND SERVICE (Python 3.10)                 |
|  [ Auth Service ]   [ Profile Router ]   [ Job Router ]   [ AI Service Router ]   |
+-------------------+----------------------+-------------------+--------------------+
                    |                      |                   |
                    v                      v                   v
+-------------------+-------+  +-----------+----------+  +-----+--------------------+
|  ML / RECS ENGINE         |  | SKILL TAXONOMY       |  | EXTERNAL XAI GROK API    |
| - Weighted Overlap (40%)  |  | - Alias Mapping      |  | - Contextual Chatbot     |
| - TF-IDF / Cosine (10%)   |  | - Canonical Terms    |  | - Mock Interview Evaluation|
| - Sub-score Breakdown     |  | - Deduplication      |  | - Secure Proxy Request   |
+-------------------+-------+  +-----------+----------+  +--------------------------+
                    |                      |
                    v                      v
+-----------------------------------------------------------------------------------+
|                        SQLALCHEMY ORM / DATABASE ENGINE                           |
|      [ Users ]   [ Profiles ]   [ Skills ]   [ Jobs ]   [ Projects ]   [ Logs ]   |
|                                (SQLite / PostgreSQL)                              |
+-----------------------------------------------------------------------------------+
"""
    add_figure_placeholder(doc, "1.1", "High-Level Architectural Conceptual Overview of AI CareerGuide", ascii_fig_1_1, "AI CareerGuide Conceptual Architecture")

    add_h2(doc, "1.8 Key Advantages & Contributions")
    add_p(doc, "The key engineering contributions and practical advantages of the AI CareerGuide platform include:", space_before=6, space_after=6)
    add_p(doc, "1. Transparent Explainable Matching: Candidates gain clear insight into why a job was recommended, including visual breakdown charts and exact matching/missing skill lists.", space_before=3, space_after=3)
    add_p(doc, "2. Standardized Taxonomy Processing: Eliminates exact keyword matching errors by canonicalizing skill variations before scoring.", space_before=3, space_after=3)
    add_p(doc, "3. Adaptive Learning Efficiency: Dynamically generates skill acquisition roadmaps that respect existing candidate knowledge, saving valuable study time.", space_before=3, space_after=3)
    add_p(doc, "4. Real-time Actionable ATS Advice: Provides specific before-and-after bullet point rewrites to improve candidate resume impact.", space_before=3, space_after=3)
    add_p(doc, "5. Secure API Gateway Integration: Leverages xAI Grok API for conversational intelligence without exposing backend credentials or API keys.", space_before=3, space_after=12)

    add_h2(doc, "1.9 Technology Overview")
    add_p(doc, "The technical stack selected for AI CareerGuide reflects modern enterprise standards for web engineering, data processing, and machine learning:", space_before=6, space_after=6)
    add_p(doc, "• Backend: Python 3.10, FastAPI asynchronous web framework, SQLAlchemy ORM, SQLite database engine (PostgreSQL-ready), Pydantic v2 data validation, PyJWT authentication, Passlib/Bcrypt password hashing, PyPDF2 & python-docx resume parsing.", space_before=3, space_after=3)
    add_p(doc, "• Frontend: React 18, Vite build system, Tailwind CSS design system, Recharts data visualization suite, Lucide-React iconography, Axios HTTP client.", space_before=3, space_after=3)
    add_p(doc, "• AI / ML: Scikit-learn NLP package, TF-IDF Vectorizer, Cosine Similarity distance metric, custom Graph/Alias Taxonomy Engine, multi-factor recommendation algorithm, xAI Grok generative API integration.", space_before=3, space_after=12)

    doc.add_page_break()

def build_chapter_2(doc):
    print("Writing Chapter 2...")
    add_h1(doc, "CHAPTER 2 – LITERATURE / TECHNOLOGY STUDY")

    add_h2(doc, "2.1 Evolution of Recommendation Systems")
    add_p(doc, "Recommendation systems represent a fundamental research area in computer science and information retrieval. Historically, recommendation models are classified into three primary paradigms:", space_before=6, space_after=6)
    add_p(doc, "1. Content-Based Filtering: Analyzes item attributes (e.g., job descriptions) and user profiles (e.g., candidate resumes) to compute similarity scores using vector space representations.", space_before=3, space_after=3)
    add_p(doc, "2. Collaborative Filtering: Recommends items based on historical interaction patterns across communities of users (e.g., user-item interaction matrices). While effective in consumer e-commerce, collaborative filtering suffers from severe cold-start problems when applied to job candidates with unique career backgrounds.", space_before=3, space_after=3)
    add_p(doc, "3. Hybrid Recommendation Engines: Combines content-based feature comparison, rule-based constraint satisfaction, and semantic NLP techniques to produce robust, cold-start resistant recommendations.", space_before=3, space_after=12)

    table_2_1_headers = ["Recommendation Model", "Primary Method", "Key Advantage", "Primary Limitation", "Applicability in Career Tech"]
    table_2_1_rows = [
        ["Collaborative Filtering", "Matrix Factorization / SVD", "Captures peer preferences", "Severe cold-start for new users", "Low (Privacy & rare repetitivity)"],
        ["Content-Based Filtering", "TF-IDF Vector Space / Cosine", "No user cold-start penalty", "Over-specialization on terms", "High (Matches skills to jobs)"],
        ["Rule-Based Constraint", "Logic predicates & weights", "Highly deterministic & transparent", "Inflexible to subtle context", "High (Education & experience filter)"],
        ["Hybrid AI Engine (Proposed)", "Multi-factor weighted overlap + TF-IDF", "Transparent, cold-start robust & semantically aware", "Requires initial taxonomy tuning", "Optimal (Used in AI CareerGuide)"]
    ]
    add_styled_table(doc, table_2_1_headers, table_2_1_rows, [1.5, 1.5, 1.4, 1.4, 1.2])

    add_h2(doc, "2.2 Natural Language Processing in Career Technologies")
    add_p(doc, "Natural Language Processing (NLP) plays a vital role in interpreting unstructured text found within resumes and job listings. Unstructured text typically contains variations in vocabulary, boilerplate phrasing, and domain jargon. Applying text normalization, tokenization, stop-word removal, and vectorization transforms text corpora into structured mathematical vectors suitable for computation.", space_before=6, space_after=12)

    add_h2(doc, "2.3 TF-IDF Vectorization & Cosine Similarity Formulation")
    add_p(doc, "The semantic matching component of the AI CareerGuide recommendation engine relies on Term Frequency-Inverse Document Frequency (TF-IDF) vectorization paired with Cosine Similarity.", space_before=6, space_after=6)
    add_p(doc, "Term Frequency (TF) measures the normalized frequency of term 't' within document 'd':", space_before=3, space_after=3)
    add_p(doc, "   TF(t, d) = ( Count of term t in document d ) / ( Total terms in document d )", space_before=3, space_after=6, italic=True)
    add_p(doc, "Inverse Document Frequency (IDF) measures how unique or informative term 't' is across all documents in corpus 'D':", space_before=3, space_after=3)
    add_p(doc, "   IDF(t, D) = log_e [ ( Total number of documents |D| ) / ( 1 + Number of documents containing term t ) ]", space_before=3, space_after=6, italic=True)
    add_p(doc, "The combined TF-IDF weight is the product: TF-IDF(t, d, D) = TF(t, d) × IDF(t, D). Once document vectors A (user bio/profile) and B (job description) are generated in vector space, Cosine Similarity is computed via the dot product normalized by vector magnitudes:", space_before=3, space_after=3)
    add_p(doc, "   Cosine Similarity(A, B) = ( A • B ) / ( ||A|| × ||B|| ) = [ Σ (A_i × B_i) ] / [ √(Σ A_i²) × √(Σ B_i²) ]", space_before=3, space_after=12, italic=True)

    add_h2(doc, "2.4 Explainable AI (XAI) Principles in Job Matching")
    add_p(doc, "Explainable Artificial Intelligence (XAI) has emerged as a crucial requirement in algorithmic hiring and decision support systems. Traditional deep learning models often operate as uninterpretable black boxes, generating match percentages without underlying rationale. AI CareerGuide adheres to XAI principles by decomposing every recommendation decision into six transparent sub-score components (Skill, Education, Experience, Project, Interest, and Semantic scores) and generating explicit human-readable reasons.", space_before=6, space_after=12)

    add_h2(doc, "2.5 Resume ATS Extraction Architectures")
    add_p(doc, "Automated Applicant Tracking Systems (ATS) utilize document ingestion pipelines to extract structured text from binary document formats (PDF, DOCX). PDF parsing involves extracting raw textual streams using byte layout analysis (e.g., via PyPDF2), while DOCX parsing accesses underlying XML structure trees (e.g., via python-docx). Text extraction is followed by keyword identification, section extraction, and matching against job descriptions.", space_before=6, space_after=12)

    add_h2(doc, "2.6 Skill Taxonomy Normalization & Alias Graphs")
    add_p(doc, "A skill taxonomy is a structured representation of technical competencies, domain concepts, and toolsets. In raw data, skills appear under numerous alias variations. The taxonomy engine normalizes alias strings to canonical canonical names, ensuring accurate skill matching.", space_before=6, space_after=12)

    add_h2(doc, "2.7 Generative AI & External LLM Orchestration")
    add_p(doc, "Generative Large Language Models (LLMs) provide advanced reasoning, conversational capabilities, and natural language synthesis. The AI CareerGuide architecture integrates external xAI Grok API endpoints via secure backend request proxying. The backend injects candidate profile context, target role parameters, and skill gap metrics into carefully structured system prompts, allowing Grok to generate customized interview feedback, career coaching responses, and resume rewrites.", space_before=6, space_after=12)

    add_h2(doc, "2.8 Backend Infrastructure Stack")
    add_p(doc, "The backend infrastructure relies on Python 3.10 and FastAPI. FastAPI provides high-performance asynchronous request handling based on ASGI standards, Pydantic type validation, and automatic OpenAPI schema generation. SQLAlchemy acts as the Object-Relational Mapper (ORM), enabling database independence between embedded SQLite execution and production PostgreSQL deployment.", space_before=6, space_after=12)

    add_h2(doc, "2.9 Frontend Application Architecture")
    add_p(doc, "The frontend client is built as a single-page application using React 18, bundled with Vite for fast module hot reloading and optimized production compilation. Styling is managed using Tailwind CSS utility classes, while visual analytical graphics (e.g., career radar charts, job readiness gauges) are rendered using Recharts.", space_before=6, space_after=12)

    add_h2(doc, "2.10 Technical Categorization of System Logic")
    add_p(doc, "To maintain technical clarity and fulfill academic evaluation criteria, Table 2.2 explicitly categorizes all system components by their underlying technology paradigm.", space_before=6, space_after=6)

    table_2_2_headers = ["System Module", "Technological Basis", "Classification Paradigm", "Execution Location"]
    table_2_2_rows = [
        ["User Authentication & RBAC", "PyJWT & Passlib / Bcrypt", "Traditional Software Logic", "Backend FastAPI"],
        ["Database Management", "SQLAlchemy ORM & SQLite", "Traditional Software Logic", "Backend Database"],
        ["Skill Normalization Engine", "Dictionary graph & Alias map", "Rule-Based Deterministic Logic", "Backend ML Module"],
        ["Skill & Education Scoring", "Jaccard & Weighted Overlap", "Deterministic Mathematical Logic", "Backend ML Module"],
        ["Semantic Matching Engine", "TF-IDF Vectorizer & Cosine Similarity", "Machine Learning / NLP", "Backend ML Module"],
        ["Resume Text Parser", "PyPDF2 & python-docx", "Document Ingestion / Parsing", "Backend Service"],
        ["Resume ATS Scoring", "Weighted keyword comparison", "Rule-Based Scoring Logic", "Backend ML Module"],
        ["Adaptive Roadmap Generator", "Prerequisite graph traversal", "Deterministic Graph Algorithm", "Backend ML Module"],
        ["AI Career Chatbot", "xAI Grok API (REST Proxy)", "Generative AI / External LLM", "External Cloud API"],
        ["AI Mock Interview Evaluator", "xAI Grok API (Structured Prompt)", "Generative AI / External LLM", "External Cloud API"],
        ["Dashboard Analytics & UI", "React 18, Recharts, Tailwind", "Frontend SPA Client Logic", "Browser Runtime"]
    ]
    add_styled_table(doc, table_2_2_headers, table_2_2_rows, [1.8, 1.8, 1.8, 1.6])

    doc.add_page_break()

def build_chapter_3(doc):
    print("Writing Chapter 3...")
    add_h1(doc, "CHAPTER 3 – PROJECT MANAGEMENT & METHODOLOGY")

    add_h2(doc, "3.1 Software Development Process Lifecycle")
    add_p(doc, "The development of AI CareerGuide followed an Agile Iterative Software Development Methodology. Agile practices allow for continuous feedback, rapid component prototyping, and incremental integration of backend API endpoints with frontend user interface components. Figure 3.1 illustrates the six-stage iterative lifecycle utilized during project execution.", space_before=6, space_after=6)

    ascii_fig_3_1 = """
+----------------------------------------------------------------------------------+
|                            AGILE ITERATIVE LIFECYCLE                             |
|                                                                                  |
|   +-------------------+    +-------------------+    +-------------------+        |
|   | 1. REQUIREMENTS   |--->| 2. SYSTEM ARCH.   |--->| 3. SPRINT CODING  |        |
|   |    & PLANNING     |    |    & DB DESIGN    |    |    & DEV SETUP    |        |
|   +-------------------+    +-------------------+    +---------+---------+        |
|                                                               |                  |
|   +-------------------+    +-------------------+              v                  |
|   | 6. INTEGRATION    |<---| 5. VERIFICATION   |<---+-------------------+        |
|   |    & DEPLOYMENT   |    |    & TESTING      |    | 4. ML & API SPRINT|        |
|   +-------------------+    +-------------------+    +-------------------+        |
+----------------------------------------------------------------------------------+
"""
    add_figure_placeholder(doc, "3.1", "Agile Iterative Software Process Lifecycle Framework", ascii_fig_3_1, "Agile Development Lifecycle Diagram")

    add_h2(doc, "3.2 Work Breakdown Structure (WBS)")
    add_p(doc, "To organize engineering tasks effectively, the project was decomposed into a Work Breakdown Structure (WBS) spanning six primary work packages (WP):", space_before=6, space_after=6)
    add_p(doc, "• WP 1: Project Management & Requirement Analysis (SRS, Feasibility Study, Architecture Design).", space_before=3, space_after=3)
    add_p(doc, "• WP 2: Backend Core Infrastructure (FastAPI setup, SQLAlchemy schemas, JWT authentication, DB seeding).", space_before=3, space_after=3)
    add_p(doc, "• WP 3: Machine Learning & Recommendation Services (Taxonomy graph, Recommender engine, ATS scorer, Roadmap generator).", space_before=3, space_after=3)
    add_p(doc, "• WP 4: External Generative AI Integration (xAI Grok service proxying, prompt engineering, chatbot & interview routes).", space_before=3, space_after=3)
    add_p(doc, "• WP 5: Frontend SPA Development (React components, Tailwind design system, Recharts integration, pages & modals).", space_before=3, space_after=3)
    add_p(doc, "• WP 6: Testing, Verification & Documentation (PyTest suite, Vite production build, manual end-to-end testing, final report).", space_before=3, space_after=12)

    add_figure_placeholder(doc, "3.2", "Work Breakdown Structure (WBS) Diagram for AI CareerGuide", None, "Work Breakdown Structure Diagram")

    add_h2(doc, "3.3 Project Scheduling & Milestone Breakdown")
    add_p(doc, "Project execution was structured across five major implementation phases. Table 3.1 details the timeline, sprint focus, and key engineering deliverables.", space_before=6, space_after=6)

    table_3_1_headers = ["Phase", "Sprint Focus", "Duration", "Key Deliverables / Milestones"]
    table_3_1_rows = [
        ["Phase 1", "Requirements & DB Schema", "Weeks 1–2", "SRS document, ER diagram, initial DB models & SQLite seed script"],
        ["Phase 2", "Backend & Auth Endpoints", "Weeks 3–4", "FastAPI routers (auth, profile, jobs), JWT token auth, Password hashing"],
        ["Phase 3", "ML Recommender & Taxonomy", "Weeks 5–6", "Taxonomy normalization graph, Multi-factor recommendation algorithm, TF-IDF engine"],
        ["Phase 4", "Frontend & AI Integration", "Weeks 7–8", "React SPA pages, Recharts dashboard, xAI Grok API proxy service, ATS analyzer"],
        ["Phase 5", "Testing & Documentation", "Weeks 9–10", "PyTest 100% pass (4/4 tests), Vite 4.92s build execution, Final DOCX Report"]
    ]
    add_styled_table(doc, table_3_1_headers, table_3_1_rows, [1.2, 1.8, 1.2, 2.8])

    add_h2(doc, "3.4 Resource Management & Skill Allocation")
    add_p(doc, "Resource allocation focused on optimizing hardware environments, Python software dependencies, React build tooling, and API key management to ensure seamless developer operations.", space_before=6, space_after=12)

    add_h2(doc, "3.5 Comprehensive Risk Management Plan")
    add_p(doc, "Risk management involved identifying, evaluating, and mitigating potential technical, operational, and external risks throughout project execution.", space_before=6, space_after=6)
    add_p(doc, "• 3.5.1 Technical & Architectural Risks: Database performance bottlenecks and state synchronization issues were mitigated by using SQLAlchemy ORM abstractions and Pydantic validation.", space_before=3, space_after=3)
    add_p(doc, "• 3.5.2 External API & Dependency Risks: External xAI Grok API latency or rate limits were addressed by implementing backend error handling, timeout controls, and structured prompt fallbacks.", space_before=3, space_after=3)
    add_p(doc, "• 3.5.3 Data Quality & Taxonomy Risks: Skill spelling variations were mitigated by establishing a dictionary-based Taxonomy Normalization Engine.", space_before=3, space_after=3)
    add_p(doc, "• 3.5.4 Operational & Security Risks: Secret API keys were isolated in backend environment variables (`.env`) to prevent exposure.", space_before=3, space_after=12)

    add_h2(doc, "3.6 Risk Analysis & Mitigation Matrix")
    add_p(doc, "Table 3.2 provides a structured overview of project risks, impact severity, probability rating, and implemented mitigation strategies.", space_before=6, space_after=6)

    table_3_2_headers = ["Risk ID", "Risk Description", "Severity", "Probability", "Mitigation Strategy Implemented"]
    table_3_2_rows = [
        ["RSK-01", "API Key Exposure in Client Code", "Critical", "Low", "Backend environment variable storage (`.env`); client calls backend proxy"],
        ["RSK-02", "External LLM Service Disruption", "High", "Medium", "Backend try-catch error handling & graceful fallback guidance messages"],
        ["RSK-03", "Non-Standard Skill Matching Failure", "Medium", "High", "Skill Taxonomy Normalization graph mapping aliases to canonical terms"],
        ["RSK-04", "PDF/DOCX Resume Parsing Exceptions", "Medium", "Medium", "Dual parser engines (PyPDF2 + python-docx) with exception catching"],
        ["RSK-05", "SQLite Database Locking on Parallel Writes", "Low", "Low", "SQLAlchemy scoped session handling; design prepared for PostgreSQL upgrade"]
    ]
    add_styled_table(doc, table_3_2_headers, table_3_2_rows, [1.0, 1.8, 1.0, 1.0, 2.2])

    doc.add_page_break()
