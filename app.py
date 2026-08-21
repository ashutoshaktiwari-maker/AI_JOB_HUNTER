import streamlit as st
import os
import json
from datetime import datetime

# Local Modules
from utils.resume_parser import extract_text_from_pdf
from utils.resume_analyzer import analyze_resume

# -------------------------------
# PAGE CONFIG
# -------------------------------

st.set_page_config(
    page_title="AI Career Copilot",
    page_icon="🤖",
    layout="wide",
)

# -------------------------------
# CUSTOM CSS
# -------------------------------

st.markdown("""
<style>

.main{
    background-color:#0f172a;
}

.block-container{
    padding-top:2rem;
}

h1,h2,h3,h4{
    color:white;
}

div[data-testid="stMetric"]{
    background:#1e293b;
    padding:20px;
    border-radius:12px;
}

</style>
""", unsafe_allow_html=True)

# -------------------------------
# SIDEBAR
# -------------------------------

st.sidebar.title("🤖 AI Career Copilot")

menu = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Resume Upload",
        "Resume Analysis",
        "Cover Letter",
        "Applications",
        "Settings"
    ]
)

st.sidebar.markdown("---")

st.sidebar.info(
"""
Version : MVP 1.0

Python + Streamlit

Future:
✔ Job Search
✔ Job Match
✔ AI Agent
✔ Telegram
"""
)

# -------------------------------
# FILE PATHS
# -------------------------------

DATA_DIR = "data"
RESUME_DIR = "resumes"

os.makedirs(DATA_DIR, exist_ok=True)
os.makedirs(RESUME_DIR, exist_ok=True)

JSON_FILE = os.path.join(DATA_DIR,"resume_data.json")

# -------------------------------
# FUNCTIONS
# -------------------------------

def save_json(data):

    with open(JSON_FILE,"w",encoding="utf-8") as f:
        json.dump(data,f,indent=4)

def load_json():

    if os.path.exists(JSON_FILE):

        with open(JSON_FILE,"r",encoding="utf-8") as f:
            return json.load(f)

    return {}

# -------------------------------
# DASHBOARD
# -------------------------------

if menu=="Dashboard":

    st.title("🤖 AI Career Copilot")

    st.caption("Your personal AI powered career assistant")

    col1,col2,col3,col4 = st.columns(4)

    with col1:
        st.metric("Resume Uploaded","Yes")

    with col2:
        st.metric("ATS Score","--")

    with col3:
        st.metric("Job Matches","--")

    with col4:
        st.metric("Applications","0")

    st.markdown("---")

    st.subheader("Welcome")

    st.write(
"""
This application helps you

✅ Analyse Resume

✅ Improve ATS Score

✅ Generate Cover Letter

✅ Match Jobs

✅ Prepare Interviews

More AI features will be added soon.
"""
)

# -------------------------------
# RESUME UPLOAD
# -------------------------------

elif menu=="Resume Upload":

    st.title("📄 Upload Resume")

    uploaded_file = st.file_uploader(
        "Upload PDF Resume",
        type=["pdf"]
    )

    if uploaded_file is not None:

        save_path = os.path.join(
            RESUME_DIR,
            uploaded_file.name
        )

        with open(save_path,"wb") as f:
            f.write(uploaded_file.getbuffer())

        st.success("Resume Uploaded Successfully!")

        st.info("Extracting Resume...")

        resume_text = extract_text_from_pdf(save_path)
        st.session_state["resume_text"] = resume_text
        st.success("Resume Parsed Successfully!")

        st.text_area(
            "Extracted Resume Text",
            resume_text,
            height=350
        )

        st.session_state["resume_text"] = resume_text
# -------------------------------
# RESUME ANALYSIS
# -------------------------------
elif menu == "Resume Analysis":
    st.title("📊 Resume Analysis")
    if "resume_text" not in st.session_state:
        st.warning("Please upload your resume first.")
    else:
        resume_text = st.session_state["resume_text"]
        with st.spinner("Analyzing Resume..."):
            result = analyze_resume(resume_text)
        st.success("Analysis Completed!")
        st.markdown("---")
        col1, col2 = st.columns(2)
        with col1:
            st.subheader("👤 Basic Information")
            st.write("**Name:**", result.get("name", "Not Found"))
            st.write("**Email:**", result.get("email", "Not Found"))
            st.write("**Phone:**", result.get("phone", "Not Found"))
        with col2:
            st.subheader("🛠 Skills")
            skills = result.get("skills", [])
            if skills:
                for skill in skills:
                    st.success(skill)
            else:
                st.warning("No Skills Detected")
        st.markdown("---")
        st.subheader("📈 ATS Score")
        skills = result.get("skills", [])
        score = min(len(skills) * 8, 100)
        st.progress(score / 100)
        st.metric("Current ATS Score", f"{score}/100")
        st.markdown("---")
        st.subheader("🤖 AI Resume Analysis")
        st.write(result.get("ai_analysis", "No AI analysis available."))
        st.subheader("💡 Resume Suggestions")
        suggestions = []
        if len(skills) < 5:
            suggestions.append("Add more technical skills.")
        if result.get("email", "") == "":
            suggestions.append("Email address missing.")
        if result.get("phone", "") == "":
            suggestions.append("Phone number missing.")
        if score < 70:
            suggestions.append("Improve project descriptions with measurable achievements.")
        if not suggestions:
            suggestions.append("Excellent! Resume looks strong.")
        for item in suggestions:
            st.info(item)
        resume_json = {
            "timestamp": datetime.now().strftime("%d-%m-%Y %H:%M"),
            "analysis": result,
            "ats_score": score,
            "suggestions": suggestions
        }
        save_json(resume_json)
        st.success("Resume analysis saved successfully.")
# -------------------------------
# COVER LETTER
# -------------------------------

elif menu == "Cover Letter":

    st.title("✉ AI Cover Letter")

    data = load_json()

    if not data:

        st.warning("Please analyse your resume first.")

    else:

        company = st.text_input("Company Name")

        role = st.text_input("Job Role")

        if st.button("Generate Cover Letter"):

            cover_letter = f"""
Dear Hiring Manager,

I am excited to apply for the position of {role} at {company}.

My experience in AI automation, Python, workflow automation,
resume analysis and business problem solving makes me confident
that I can contribute effectively to your organization.

I enjoy building AI powered solutions that improve productivity
and automate repetitive business tasks.

Thank you for your time and consideration.

Sincerely,

{data['analysis'].get('name','Candidate')}
"""

            st.text_area(
                "Generated Cover Letter",
                cover_letter,
                height=350
            )

# -------------------------------
# APPLICATIONS
# -------------------------------

elif menu == "Applications":

    st.title("📋 Applications")

    st.info(
"""
Future Version

✔ Applied Jobs

✔ Saved Jobs

✔ Job Tracker

✔ Telegram Notification

✔ Auto Follow-up
"""
    )

# -------------------------------
# SETTINGS
# -------------------------------

elif menu == "Settings":

    st.title("⚙ Settings")

    st.write("Application Version")

    st.success("AI Career Copilot MVP 1.0")

    st.write("Developer")

    st.info("Ashutosh Tiwari")

    st.markdown("---")

    if st.button("Clear Resume Data"):

        if os.path.exists(JSON_FILE):

            os.remove(JSON_FILE)

            st.success("Resume data deleted successfully.")

# -------------------------------
# FOOTER
# -------------------------------

st.markdown("---")

st.caption("🚀 AI Career Copilot | MVP Version 1.0")