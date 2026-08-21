import re
import ollama


def analyze_resume(text):

    # -------------------------
    # Email
    # -------------------------
    email = re.findall(
        r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
        text
    )

    # -------------------------
    # Phone
    # -------------------------
    phone = re.findall(
        r"\+?\d[\d\s-]{8,15}",
        text
    )

    # -------------------------
    # Skills
    # -------------------------
    skills = []

    skill_list = [
        "Python",
        "Java",
        "C++",
        "SQL",
        "Excel",
        "Power BI",
        "Machine Learning",
        "AI",
        "Generative AI",
        "LLM",
        "LangChain",
        "LangGraph",
        "RAG",
        "Vector Database",
        "FAISS",
        "ChromaDB",
        "Streamlit",
        "FastAPI",
        "Git",
        "GitHub",
        "Docker",
        "AWS",
        "Azure",
        "OpenAI",
        "Ollama",
        "n8n",
        "Make",
        "Automation",
        "REST API"
    ]

    for skill in skill_list:
        if skill.lower() in text.lower():
            skills.append(skill)

    # -------------------------
    # ATS Score
    # -------------------------
    ats_score = min(40 + (len(skills) * 5), 100)

    # -------------------------
    # Prompt
    # -------------------------
    prompt = f"""
You are an expert ATS Resume Reviewer.

Analyze the following resume.

Provide:

1. Professional Summary

2. Strengths

3. Weaknesses

4. Missing Skills

5. Improvement Suggestions

Resume:

{text}
"""

    # -------------------------
    # Ollama
    # -------------------------
    try:

        response = ollama.chat(
            model="hermes3:3b",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        ai_analysis = response["message"]["content"]

    except Exception as e:

        ai_analysis = f"Ollama Error: {str(e)}"

    # -------------------------
    # Return
    # -------------------------
    return {

        "email": email[0] if email else "",

        "phone": phone[0] if phone else "",

        "skills": skills,

        "ats_score": ats_score,

        "ai_analysis": ai_analysis

    }