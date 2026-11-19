import httpx
import json
from typing import Dict, Any, List
from backend.app.config import settings

def call_grok_xai_api(prompt: str, system_content: str = "You are Grok, a highly intelligent, helpful AI assistant specializing in career guidance.") -> str:
    """
    Calls the xAI Grok API endpoint using provided Authorization Bearer token.
    Uses model: grok-4.6 with input payload.
    """
    if not settings.XAI_API_KEY:
        return None
        
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {settings.XAI_API_KEY}"
    }
    
    payload = {
        "model": "grok-4.6",
        "input": [
            {
                "role": "system",
                "content": system_content
            },
            {
                "role": "user",
                "content": prompt
            }
        ]
    }
    
    try:
        with httpx.Client(timeout=12.0) as client:
            resp = client.post("https://api.x.ai/v1/responses", json=payload, headers=headers)
            if resp.status_code == 200:
                data = resp.json()
                if "output" in data and isinstance(data["output"], list) and len(data["output"]) > 0:
                    first_out = data["output"][0]
                    if isinstance(first_out, dict) and "content" in first_out:
                        return first_out["content"]
                if "choices" in data and len(data["choices"]) > 0:
                    return data["choices"][0]["message"]["content"]
                if "response" in data:
                    return data["response"]
                    
            chat_payload = {
                "model": "grok-2-1212",
                "messages": [
                    {"role": "system", "content": system_content},
                    {"role": "user", "content": prompt}
                ]
            }
            resp_chat = client.post("https://api.x.ai/v1/chat/completions", json=chat_payload, headers=headers)
            if resp_chat.status_code == 200:
                data_chat = resp_chat.json()
                if "choices" in data_chat and len(data_chat["choices"]) > 0:
                    return data_chat["choices"][0]["message"]["content"]
    except Exception as e:
        print(f"xAI Grok API call error: {e}")
        
    return None

def generate_grok_skill_map_guidance(structured_payload: Dict[str, Any]) -> str:
    """
    Generates Grok AI learning strategy guidance based strictly on structured application skill map data.
    Enforces strict system prompt prohibiting skill invention.
    """
    system_prompt = (
        "You are an AI career guidance assistant.\n"
        "You receive structured career, skill, job and user-profile data from a career recommendation system.\n"
        "Your job is to explain the recommended career path clearly and personalize the learning strategy.\n"
        "Never invent user experience, skills, qualifications or achievements.\n"
        "Never claim that a skill is required unless it is present in the supplied career or job data.\n"
        "If information is missing, clearly state that it is missing.\n"
        "Prioritize practical learning steps.\n"
        "Explain why each recommended skill is useful.\n"
        "Recommend projects that match the user's current level.\n"
        "Do not guarantee employment or job selection."
    )
    
    prompt = (
        f"Target Role: {structured_payload.get('target_role')}\n"
        f"Mastered Skills: {', '.join(structured_payload.get('mastered_skills', []))}\n"
        f"Missing High Priority Skills: {', '.join(structured_payload.get('priority_learning_skills', []))}\n\n"
        f"Please provide personalized learning sequence advice, explaining why the top priority missing skill should be learned next, "
        f"and suggest a practical project build."
    )
    
    grok_reply = call_grok_xai_api(prompt, system_prompt)
    if grok_reply:
        return grok_reply
        
    # Local fallback
    target = structured_payload.get('target_role', 'Software Developer')
    priors = structured_payload.get('priority_learning_skills', ['REST API', 'Docker'])
    p1 = priors[0] if priors else "Docker"
    return (
        f"### AI Learning Strategy for {target}\n\n"
        f"Based on your profile data, your highest priority skill to acquire next is **{p1}**. "
        f"Learning **{p1}** completes your foundational prerequisite sequence and opens up practical full-stack deployment capabilities.\n\n"
        f"**Recommended Action Plan:**\n"
        f"1. Focus on practical exercises for **{p1}** (approx 20 hours estimated effort).\n"
        f"2. Build a portfolio project integrating **{p1}** with your existing skills.\n"
        f"3. Update your ATS resume to highlight project metrics using this skill!"
    )

def generate_career_chat_response(user_message: str, user_profile: Dict[str, Any]) -> str:
    """
    Generates intelligent profile-contextual response to user career questions.
    """
    name = user_profile.get("full_name", "there")
    target_role = user_profile.get("target_role", "Software Developer")
    skills = user_profile.get("skills", [])
    skills_str = ", ".join(skills[:6]) if skills else "your skills"
    deg = user_profile.get("degree", "your degree")
    
    system_prompt = (
        f"You are Grok, a highly intelligent, helpful AI Career Guidance Assistant for candidate {name}. "
        f"Candidate Target Goal: {target_role}. Education: {deg}. Current Acquired Skills: {skills_str}. "
        f"Provide concise, actionable, encouraging career guidance."
    )
    
    grok_reply = call_grok_xai_api(user_message, system_prompt)
    if grok_reply:
        return grok_reply

    msg = user_message.strip().lower()
    
    if "meaning of life" in msg:
        return "42! But in terms of your career journey, it's about continuously learning, building impactful projects, and solving real-world challenges!"
    elif "jobs can i apply" in msg or "what jobs" in msg or "suitable for me" in msg:
        return (
            f"Hello {name}! Based on your current profile ({deg}) and skills in **{skills_str}**, "
            f"you are well-suited for roles such as **{target_role}**, **Backend Developer**, or **Python Developer**. "
            f"Check your Job Recommendation Dashboard to see detailed match scores and missing skill breakdowns for active postings!"
        )
    elif "ready for" in msg or "am i ready" in msg or "job readiness" in msg:
        return (
            f"For a **{target_role}** position, your current profile readiness is estimated at around **78%**. "
            f"You have strong core skills in **{skills_str}**. To become 100% job-ready, we recommend strengthening your project portfolio with containerization (Docker) and RESTful API deployment!"
        )
    elif "skills should i learn" in msg or "missing skills" in msg or "what to learn" in msg:
        return (
            f"To excel as a **{target_role}**, the top industry-in-demand skills you should prioritize learning next are:\n"
            f"1. **Containerization:** Docker & Kubernetes\n"
            f"2. **Cloud Deployment:** AWS / GCP Basics\n"
            f"3. **Testing:** Unit Testing & PyTest\n"
            f"4. **API Security:** OAuth2 & JWT Authentication\n\n"
            f"Visit the **AI Skill Map** tab for your interactive dependency graph and custom learning plan!"
        )
    elif "projects" in msg or "what projects" in msg or "portfolio" in msg:
        return (
            f"To make your resume stand out for **{target_role}** recruiters, build these high-impact projects:\n"
            f"• **AI Resume & Career Portal:** (Flask/FastAPI + React + Machine Learning)\n"
            f"• **Real-Time Data Streaming Pipeline:** (Kafka + PostgreSQL + Python)\n"
            f"• **Microservices E-Commerce API:** (Docker + Redis + JWT Auth)\n\n"
            f"Check our **Projects Recommendation** section to view step-by-step feature guides!"
        )
    elif "how to become" in msg or "career path" in msg:
        return (
            f"To transition into a successful **{target_role}**:\n"
            f"Stage 1: Master core language fundamentals ({skills_str}).\n"
            f"Stage 2: Practice Data Structures & Algorithms on LeetCode/HackerRank.\n"
            f"Stage 3: Build 2-3 full-stack projects using modern frameworks.\n"
            f"Stage 4: Optimize your resume with our ATS Analyzer and start applying!"
        )
    else:
        return (
            f"As your AI Career Coach, I'm here to guide you toward your goal of becoming a **{target_role}**. "
            f"Currently, your profile includes skills in **{skills_str}**. "
            f"Feel free to ask me about job match compatibility, learning roadmaps, resume ATS enhancement, or project ideas!"
        )

def evaluate_interview_answer(question_text: str, user_answer: str, target_role: str) -> Dict[str, Any]:
    """
    Evaluates a user's mock interview response and returns score, feedback, and improved response.
    """
    answer_len = len(user_answer.strip())
    
    if answer_len < 15:
        score = 45.0
        feedback = "Your response is too brief. In technical interviews, elaborate using the STAR method (Situation, Task, Action, Result)."
        key_improvements = ["Elaborate on technical implementation details", "Mention specific tools/technologies used", "Describe quantitative impact or outcome"]
    elif answer_len < 50:
        score = 65.0
        feedback = "Good start! You covered the core concept, but adding a practical project example or system design detail will impress interviewers."
        key_improvements = ["Include a concrete scenario where you applied this", "Highlight performance/optimization considerations"]
    else:
        score = 88.0
        feedback = "Excellent response! Clear technical explanation with strong structure and relevant industry context."
        key_improvements = ["Maintain this clear structure", "Keep responses punchy and focused"]
        
    sample_answer = (
        f"A strong response to '{question_text}' should clearly state the definition, explain the underlying mechanism, "
        f"and share a practical experience. For example: 'In my recent project, I implemented this by configuring ... "
        f"which resulted in 30% faster execution and zero downtime.'"
    )
    
    return {
        "score": score,
        "feedback": feedback,
        "key_improvements": key_improvements,
        "sample_enhanced_answer": sample_answer
    }

def generate_job_preparation_guide(job_dict: Dict[str, Any], user_dict: Dict[str, Any], missing_skills: List[str]) -> Dict[str, Any]:
    """
    Generates a personalized, comprehensive AI preparation guide for a candidate applying to a specific job.
    Uses Grok API if available, with intelligent rule-based fallback.
    """
    title = job_dict.get("title", "Software Developer")
    company = job_dict.get("company_name", "the hiring company")
    req_skills = job_dict.get("required_skills", [])
    user_skills = user_dict.get("skills", [])
    
    missing_str = ", ".join(missing_skills) if missing_skills else "None"
    req_str = ", ".join(req_skills) if req_skills else "Core programming fundamentals"
    
    prompt = (
        f"Generate a customized 4-day interview preparation guide for a candidate applying for the role of '{title}' at '{company}'.\n"
        f"Candidate matched skills: {', '.join(user_skills[:6])}\n"
        f"Missing skills to brush up: {missing_str}\n"
        f"Required skills: {req_str}\n"
        f"Return a structured JSON with keys: summary, priority_topics (list), mock_interview_questions (list of 3 items), project_pitch_tips (list), action_plan (list of 4 day steps)."
    )
    
    ai_raw = call_grok_xai_api(prompt, system_content="You are an expert tech hiring manager and interview coach. Return valid JSON only.")
    if ai_raw:
        try:
            # clean possible markdown codeblock
            cleaned = ai_raw.strip()
            if cleaned.startswith("```"):
                lines = cleaned.split("\n")
                cleaned = "\n".join(lines[1:-1] if lines[-1].startswith("```") else lines[1:])
            data = json.loads(cleaned)
            if isinstance(data, dict) and "priority_topics" in data:
                return data
        except Exception:
            pass

    # Heuristic fallback
    priority_topics = []
    if missing_skills:
        for s in missing_skills[:4]:
            priority_topics.append({
                "topic": s,
                "urgency": "High",
                "focus": f"Review core syntax, standard library features, and common design patterns for {s}."
            })
    for s in req_skills[:2]:
        if s not in missing_skills:
            priority_topics.append({
                "topic": f"{s} Architecture & Edge Cases",
                "urgency": "Medium",
                "focus": f"Be ready to explain how you used {s} in your previous projects with quantifiable metrics."
            })

    mock_questions = [
        f"How would you architect a scalable solution for {title} requirements using {req_skills[0] if req_skills else 'modern frameworks'}?",
        f"Can you walk us through a production debugging scenario where you had to diagnose performance bottlenecks in {company}'s tech domain?",
        f"Explain how you would handle trade-offs between speed of delivery and code maintainability when implementing {req_skills[1] if len(req_skills) > 1 else 'new features'}."
    ]

    project_tips = [
        f"Highlight how your projects leverage {user_skills[0] if user_skills else 'core tech'} to solve actual business problems.",
        "Emphasize metrics: mention response time improvements, test coverage percentages, or user engagement numbers.",
        f"Be prepared to open your GitHub repository code and explain architectural decisions clearly."
    ]

    action_plan = [
        {"day": "Day 1", "title": "Skill Gaps & Core Syntax", "details": f"Revise key syntax and concepts in: {missing_str if missing_skills else 'Core Algorithms'}."},
        {"day": "Day 2", "title": "System Design & Problem Solving", "details": f"Practice 3 LeetCode medium questions and review high-level architecture for {title}."},
        {"day": "Day 3", "title": "Project Storytelling (STAR Method)", "details": "Structure 3 STAR stories detailing challenges, technical choices, and outcomes."},
        {"day": "Day 4", "title": "Mock Interview & Company Research", "details": f"Review {company}'s products, mission, and recent engineering blogs before the call."}
    ]

    return {
        "summary": f"Targeted preparation plan for {title} at {company}. Focus on bridging {len(missing_skills)} missing skills while emphasizing your proven experience in {', '.join(user_skills[:3])}.",
        "priority_topics": priority_topics,
        "mock_interview_questions": mock_questions,
        "project_pitch_tips": project_tips,
        "action_plan": action_plan
    }
