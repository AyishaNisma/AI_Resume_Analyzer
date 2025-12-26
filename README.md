AI Resume Analyzer 📄🚀
A full-stack application that provides an automated ATS (Applicant Tracking System) Score, identifies Skill Gaps, and generates AI-powered feedback for job seekers. Built with a FastAPI backend and a modern, "glassmorphism" Streamlit frontend.

🌟 Key Features
Multi-Format Support: Upload resumes in PDF, DOCX, or TXT formats.
Skill Extraction: Automatically matches resume content against industry-standard skill sets for roles like SDE.
ATS Scoring: Calculates a score based on technical skills, project highlights, and work experience.
Gap Analysis: Identifies missing keywords and structural issues (e.g., missing achievements or internships).
PDF Report Generation: Export your detailed analysis and improvement tips into a clean PDF report.
Modern UI: Sleek, dark-themed interface with glassmorphism effects and real-time progress bars.

🛠️ Tech Stack

Component               Technology
Frontend                 Streamlit 
Backend                   FastAPI
AI/LLM               OpenAI & Google Generative AI 
Text Extraction        "pdfplumber, docx2txt "
Report Generation           fpdf2 