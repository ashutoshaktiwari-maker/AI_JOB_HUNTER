import os
import requests
from dotenv import load_dotenv

load_dotenv()

JOOBLE_API_KEY = os.getenv("JOOBLE_API_KEY")

# Countries to search
COUNTRIES = [
    "India",
    "United States",
    "United Kingdom",
    "Canada",
    "Germany",
    "Australia",
    "Netherlands",
    "Ireland",
    "Singapore",
    "New Zealand",
    "UAE"
]

# Keywords matching your profile
KEYWORDS = [
    "AI Automation Engineer",
    "AI Automation",
    "AI Operations",
    "Workflow Automation",
    "Prompt Engineer",
    "LLM",
    "AI Support Engineer",
    "Technical Support",
    "Customer Success",
    "Solutions Engineer",
    "Python Automation",
    "n8n",
    "Make.com",
    "OpenAI",
    "ChatGPT",
    "AI Consultant"
]

# Remove these jobs
BLOCK_WORDS = [
    "Senior",
    "Lead",
    "Principal",
    "Director",
    "Manager",
    "Architect"
]


def search_jobs(page=1):

    url = f"https://jooble.org/api/{JOOBLE_API_KEY}"

    all_jobs = []
    seen = set()

    for country in COUNTRIES:

        for keyword in KEYWORDS:

            payload = {
                "keywords": keyword,
                "location": country,
                "page": page
            }

            try:

                response = requests.post(url, json=payload, timeout=20)

                if response.status_code != 200:
                    continue

                data = response.json()

                if "jobs" not in data:
                    continue

                for job in data["jobs"]:

                    title = job.get("title", "")

                    if any(word.lower() in title.lower() for word in BLOCK_WORDS):
                        continue

                    unique = (
                        title,
                        job.get("company", ""),
                        job.get("location", "")
                    )

                    if unique in seen:
                        continue

                    seen.add(unique)

                    all_jobs.append(job)

            except Exception:
                pass

    return {
        "jobs": all_jobs
    }