import streamlit as st
import re
import math
import pdfplumber

# =========================
# PAGE CONFIG
# =========================
st.set_page_config(
    page_title="Automated Resume Relevance Checker",
    page_icon="📄",
    layout="centered"
)

print("🔥 THIS IS THE NEW SINGLE-FILE APP 🔥")

# =========================
# HELPERS
# =========================
def read_txt(file):
    return file.read().decode("utf-8", errors="ignore")

def read_pdf(file):
    text = ""
    with pdfplumber.open(file) as pdf:
        for page in pdf.pages:
            text += page.extract_text() or ""
    return text

def extract_skills(text):
    skills = [
        "python", "machine learning", "deep learning", "nlp",
        "data analysis", "pandas", "numpy", "sql", "statistics"
    ]
    text = text.lower()
    return {skill for skill in skills if skill in text}

def hard_skill_match(resume_text, jd_text):
    resume_skills = extract_skills(resume_text)
    jd_skills = extract_skills(jd_text)

    matched = resume_skills & jd_skills
    missing = jd_skills - resume_skills

    score = round((len(matched) / len(jd_skills)) * 100, 2) if jd_skills else 0.0

    return matched, missing, score

def semantic_similarity(text1, text2):
    words1 = set(re.findall(r"\w+", text1.lower()))
    words2 = set(re.findall(r"\w+", text2.lower()))
    if not words1 or not words2:
        return 0.0
    return round((len(words1 & words2) / len(words2)) * 100, 2)

def verdict(score):
    if score >= 70:
        return "High Fit"
    elif score >= 40:
        return "Medium Fit"
    return "Low Fit"

def feedback_from_missing(missing):
    return {
        "keywords": list(missing),
        "projects": [f"Build a project using {skill}" for skill in missing]
    }

def rewrite_suggestions(missing):
    rewrites = {}
    for skill in missing:
        rewrites[skill] = [
            f"Worked extensively with {skill} in real-world projects.",
            f"Applied {skill} concepts to solve industry-relevant problems."
        ]
    return rewrites

# =========================
# UI
# =========================
st.title("📄 Automated Resume Relevance Checker")
st.caption("Clear. Deterministic. Hackathon-ready.")

st.divider()

resume_text = st.text_area("Paste Resume", height=150)
resume_file = st.file_uploader("Or Upload Resume (PDF/TXT)", type=["pdf", "txt"])

jd_text = st.text_area("Paste Job Description", height=150)
jd_file = st.file_uploader("Or Upload Job Description (PDF/TXT)", type=["pdf", "txt"])

if st.button("🔍 Analyze Resume"):

    if not resume_text and resume_file:
        resume_text = read_pdf(resume_file) if resume_file.name.endswith(".pdf") else read_txt(resume_file)

    if not jd_text and jd_file:
        jd_text = read_pdf(jd_file) if jd_file.name.endswith(".pdf") else read_txt(jd_file)

    if not resume_text or not jd_text:
        st.error("Both Resume and Job Description are required.")
        st.stop()

    matched, missing, hard_score = hard_skill_match(resume_text, jd_text)
    semantic_score = semantic_similarity(resume_text, jd_text)

    final_score = round((0.6 * hard_score) + (0.4 * semantic_score), 2)
    result = verdict(final_score)

    st.divider()
    st.header("📊 Results")

    st.metric("Final Score (%)", final_score)
    st.write(f"**Verdict:** {result}")

    col1, col2 = st.columns(2)
    with col1:
        st.success("Matched Skills")
        st.write(list(matched) or "None")
    with col2:
        st.error("Missing Skills")
        st.write(list(missing) or "None")

    st.subheader("📈 Breakdown")
    st.write(f"Hard Skill Match: {hard_score}%")
    st.write(f"Semantic Match: {semantic_score}%")

    st.divider()
    st.header("🚀 How to Improve")

    fb = feedback_from_missing(missing)

    st.subheader("🔑 Keywords to Add")
    for k in fb["keywords"]:
        st.write("•", k)

    st.subheader("🛠 Project Ideas")
    for p in fb["projects"]:
        st.write("•", p)

    st.divider()
    st.header("✍️ Resume Bullet Auto-Rewrite")

    rewrites = rewrite_suggestions(missing)
    for skill, bullets in rewrites.items():
        st.markdown(f"**{skill}**")
        for b in bullets:
            st.write("•", b)

    report = f"""
FINAL SCORE: {final_score}%
VERDICT: {result}

MATCHED: {matched}
MISSING: {missing}
"""

    st.download_button(
        "⬇️ Download Report",
        report,
        file_name="resume_report.txt"
    )
