import ollama

MODEL = "hermes3:3b"

def match_resume_to_job(resume_text, job_description):
    prompt = f"""
You are an ATS and hiring expert.

Compare the following resume with the job description.

Resume:
{resume_text}

Job Description:
{job_description}

Return ONLY in this format:

MATCH_SCORE: <number>

MATCHING_SKILLS:
- skill1
- skill2

MISSING_SKILLS:
- skill1
- skill2

RECOMMENDATION:
<short recommendation>
"""

    response = ollama.chat(
        model=MODEL,
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return response["message"]["content"]