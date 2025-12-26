import streamlit as st
import requests
import pdfplumber
import docx2txt
from fpdf import FPDF

st.set_page_config(page_title="AI Resume Analyzer", layout="wide")

BACKEND_URL = "http://127.0.0.1:8000"

# ===================== CSS =====================
st.markdown("""
<style>

/* APP BACKGROUND */
.stApp {
    background: linear-gradient(135deg, #0f2027, #203a43, #2c5364);
}

/* HEADINGS & LABELS */
h1, h2, h3, h4, h5, h6, p, label, span {
    color: #f8fafc !important;
}

/* ===== FILE UPLOADER ===== */
[data-testid="stFileUploader"] section {
    background-color: #1f3a44 !important;
    color: #f8fafc !important;
    border-radius: 14px;
}

[data-testid="stFileUploader"] * {
    color: #f8fafc !important;
}

/* ===== TEXT AREA ===== */
textarea {
    background-color: #0f172a !important;
    color: #f8fafc !important;
    caret-color: #f8fafc !important;
    border-radius: 12px !important;
}

/* ===== TEXT INPUT ===== */
input {
    background-color: #0f172a !important;
    color: #f8fafc !important;
    caret-color: #f8fafc !important;
    border-radius: 12px !important;
}

/* PLACEHOLDER TEXT */
textarea::placeholder,
input::placeholder {
    color: #94a3b8 !important;
}

/* BUTTON */
.stButton > button {
    background: linear-gradient(135deg, #22c55e, #16a34a);
    color: white !important;
    font-weight: 600;
    border-radius: 12px;
    border: none;
}

/* METRIC VALUE */
[data-testid="stMetricValue"] {
    color: #22c55e !important;
}

/* ALERTS */
[data-testid="stAlert"] {
    background-color: rgba(239, 68, 68, 0.25) !important;
    color: #f8fafc !important;
}

/* GLASS CARD */
.glass {
    background: rgba(255,255,255,0.12);
    padding: 25px;
    border-radius: 18px;
    margin-bottom: 25px;
    box-shadow: 0 12px 30px rgba(0,0,0,0.3);
}

</style>
""", unsafe_allow_html=True)

# ===================== HEADER =====================
st.markdown("<h1 style='text-align:center;'>AI Resume Analyzer</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center;'>ATS Score • Skill Match • AI Feedback</p>", unsafe_allow_html=True)

# ===================== FUNCTIONS =====================
def extract_text(file):
    if not file:
        return ""
    ext = file.name.split(".")[-1].lower()
    if ext == "pdf":
        text = ""
        with pdfplumber.open(file) as pdf:
            for page in pdf.pages:
                text += page.extract_text() or ""
        return text
    elif ext == "docx":
        return docx2txt.process(file)
    elif ext == "txt":
        return file.read().decode("utf-8", errors="ignore")
    return ""

# ===================== INPUT =====================
st.markdown("<div class='glass'>", unsafe_allow_html=True)
uploaded = st.file_uploader("📄 Upload Resume (PDF / DOCX / TXT)")
resume_text = st.text_area("✍️ Or paste resume text", height=220)
role = st.text_input("🎯 Target Role (e.g., SDE)")
st.markdown("</div>", unsafe_allow_html=True)

# ===================== ANALYZE =====================
if st.button("🚀 Analyze Resume"):
    text = extract_text(uploaded) if uploaded else resume_text

    if not text.strip():
        st.error("Please upload or paste resume text.")
    else:
        response = requests.post(
            f"{BACKEND_URL}/analyze-text",
            json={"resume_text": text, "target_role": role}
        ).json()

        st.markdown("<div class='glass'>", unsafe_allow_html=True)
        st.subheader(f"🎯 Target Role: {response.get('target_role')}")
        st.metric("ATS Score", f"{response.get('ats_score')}%")
        st.progress(response.get("ats_score", 0) / 100)
        st.metric("Skill Match", f"{response.get('skill_match_percent')}%")
        st.progress(response.get("skill_match_percent", 0) / 100)
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown("<div class='glass'>", unsafe_allow_html=True)
        st.subheader("🤖 AI Feedback")
        st.write(response.get("ai_feedback"))
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown("<div class='glass'>", unsafe_allow_html=True)
        st.subheader("⚠️ Improvements Needed")
        for issue in response.get("issues", []):
            st.warning(issue)
        st.markdown("</div>", unsafe_allow_html=True)

        # ===================== PDF =====================
        pdf = FPDF()
        pdf.add_page()
        pdf.set_font("Arial", size=12)
        pdf.multi_cell(0, 8, f"""
AI Resume Analysis Report

Target Role: {response.get('target_role')}
ATS Score: {response.get('ats_score')}%
Skill Match: {response.get('skill_match_percent')}%

Matched Skills:
{', '.join(response.get('matched_skills', []))}

Missing Skills:
{', '.join(response.get('missing_skills', []))}

AI Feedback:
{response.get('ai_feedback')}
""")

        pdf_file = "resume_analysis_report.pdf"
        pdf.output(pdf_file)

        with open(pdf_file, "rb") as f:
            st.download_button("📄 Download PDF Report", f, file_name=pdf_file)
