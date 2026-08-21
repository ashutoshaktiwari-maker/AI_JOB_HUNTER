import ollama

def tailor_resume(resume_text, job_description):

    prompt = f"""
You are an ATS Resume Expert.

Resume:
{resume_text}

Job Description:
{job_description}

Rewrite the resume so it:
- Matches ATS keywords
- Improves impact
- Keeps information truthful
- Uses professional formatting
- Does NOT invent experience

Return only the improved resume.
"""

    response = ollama.chat(
        model="llama3.2",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return response["message"]["content"]