import streamlit as st
from utils.job_search import search_jobs
from utils.job_matcher import match_resume_to_job
from utils.resume_tailor import tailor_resume

st.set_page_config(page_title="AI Job Search", page_icon="🌍")

st.title("🌍 AI Remote Job Search")

st.caption(
    "Searching Remote AI Jobs across India, USA, UK, Germany, Australia, Canada, Netherlands, Ireland, UAE, Singapore & New Zealand"
)

if "jobs" not in st.session_state:
    st.session_state["jobs"] = None

if st.button("🔍 Search Jobs", use_container_width=True):

    with st.spinner("Searching remote jobs..."):

        st.session_state["jobs"] = search_jobs()

jobs = st.session_state["jobs"]

if jobs:

    if "jobs" in jobs and len(jobs["jobs"]) > 0:

        st.success(f"Found {len(jobs['jobs'])} matching jobs")

        for index, job in enumerate(jobs["jobs"]):

            with st.container(border=True):

                st.subheader(f"💼 {job.get('title','No Title')}")

                col1, col2 = st.columns(2)

                with col1:
                    st.write(f"🏢 **Company** : {job.get('company','Unknown')}")
                    st.write(f"📍 **Location** : {job.get('location','Unknown')}")

                with col2:

                    salary = (
                        job.get("salary")
                        or job.get("salaryText")
                        or job.get("salary_text")
                        or "Not Mentioned"
                    )

                    st.write(f"💰 **Salary** : {salary}")

                    if job.get("type"):
                        st.write(f"💼 **Type** : {job.get('type')}")

                st.markdown("---")

                job_description = job.get("snippet", "")

                st.write(job_description)

                st.markdown("")

                if "resume_text" in st.session_state:

                    c1, c2 = st.columns(2)

                    with c1:

                        if st.button(
                            "🎯 AI Match",
                            key=f"match_{index}",
                            use_container_width=True,
                        ):

                            with st.spinner("Analyzing Resume..."):

                                result = match_resume_to_job(
                                    st.session_state["resume_text"],
                                    job_description,
                                )

                            st.session_state[f"match_{index}"] = result

                    with c2:

                        if st.button(
                            "✨ Tailor Resume",
                            key=f"tailor_{index}",
                            use_container_width=True,
                        ):

                            with st.spinner("Optimizing Resume..."):

                                tailored = tailor_resume(
                                    st.session_state["resume_text"],
                                    job_description,
                                )

                            st.session_state[f"tailored_{index}"] = tailored