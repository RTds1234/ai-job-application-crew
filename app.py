# app.py - styled Streamlit UI that runs the crew directly (Option B)
import re
import streamlit as st
from src.crew import run_crew
from src.ui_style import show_banner

st.set_page_config(page_title="AI Job Crew", page_icon="🚀", layout="wide")
show_banner()  # gradient header + agent cards
left, right = st.columns(2)  # two text boxes side by side
resume = left.text_area("📄 Your resume text", height=250,max_chars=8000)
job_description = right.text_area("💼 Job description", height=250,max_chars=8000)
if st.button("✨ Generate my application", type="primary", use_container_width=True):
    if len(resume) < 50 or len(job_description) < 30:
        st.warning("Please paste a longer resume and job description.")
        st.stop()
    with st.spinner("The AI crew is working... this can take a minute."):
        try:
            result = run_crew(resume, job_description)  # direct call, no API
        except Exception as error:
            st.error(f"Could not get a result: {error}")
            st.stop()
    st.balloons()
    # Look for text like "78/100" in the analysis to draw a score bar
    found = re.search(r"(\d{1,3})\s*(?:/|out of)\s*100", result["skills_match"])
    if found:
        score = min(int(found.group(1)), 100)
        st.metric("Match score", f"{score}/100")
        st.progress(score / 100)
    tab1, tab2, tab3 = st.tabs(["📊 Skills Match", "📝 Cover Letter", "🎯 Interview Prep"])
    tab1.write(result["skills_match"])
    tab2.write(result["documents"])
    tab2.download_button("⬇️ Download", result["documents"], "application.txt")
    tab3.write(result["interview_prep"])