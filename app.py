import streamlit as st
from resume_parser import extract_text_from_pdf
from job_matcher import match_skills

st.title("AI Resume Analyzer")

uploaded_file = st.file_uploader("Upload your resume (PDF)", type="pdf")

job_description = st.text_area("Paste Job Description")

if uploaded_file and job_description:
    with open("temp.pdf", "wb") as f:
        f.write(uploaded_file.getbuffer())

    resume_text = extract_text_from_pdf("temp.pdf")
    resume_skills = match_skills(resume_text)
    job_skills = match_skills(job_description)

    matched = set(resume_skills) & set(job_skills)
    score = int((len(matched) / max(len(job_skills), 1)) * 100)

    st.subheader(f"Match Score: {score}%")
    st.write("Matched Skills:", list(matched))
    st.write("Missing Skills:", list(set(job_skills) - matched))
