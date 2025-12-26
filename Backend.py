from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class ResumeInput(BaseModel):
    resume_text: str
    target_role: str

ROLE_SKILLS = {
    "sde": {
        "Data Structures": ["data structures", "dsa", "ds"],
        "Algorithms": ["algorithms", "algorithm", "algo"],
        "Python": ["python"],
        "Java": ["java"],
        "C++": ["c++", "cpp"],
        "OOPS": ["oops", "oop", "object oriented"],
        "Git": ["git", "github", "version control"],
        "SQL": ["sql", "mysql", "postgres", "database"]
    }
}

@app.get("/")
def root():
    return {"status": "Backend running"}

@app.post("/analyze-text")
def analyze_resume(data: ResumeInput):
    resume = data.resume_text.lower()
    role = data.target_role.lower()

    skills = ROLE_SKILLS.get(role, {})
    matched, missing, issues = [], [], []

    for skill, variations in skills.items():
        if any(v in resume for v in variations):
            matched.append(skill)
        else:
            missing.append(skill)

    skill_score = (len(matched) / len(skills)) * 60 if skills else 0
    structure_score = 0

    if "project" in resume:
        structure_score += 15
    else:
        issues.append("Projects section is missing or not clearly highlighted.")

    if any(w in resume for w in ["intern", "internship", "experience"]):
        structure_score += 15
    else:
        issues.append("No internship or work experience mentioned.")

    if any(w in resume for w in ["achievement", "award"]):
        structure_score += 10
    else:
        issues.append("Achievements are missing. Add measurable results.")

    ats_score = round(skill_score + structure_score)

    if missing:
        ai_feedback = (
            f"For the role of {data.target_role}, your resume lacks skills such as "
            f"{', '.join(missing)}. Strengthen projects with measurable impact."
        )
    else:
        ai_feedback = (
            f"Your resume aligns well with the {data.target_role} role and is ATS friendly."
        )

    return {
        "target_role": data.target_role,
        "ats_score": ats_score,
        "skill_match_percent": round((len(matched) / len(skills)) * 100) if skills else 0,
        "matched_skills": matched,
        "missing_skills": missing,
        "issues": issues,
        "ai_feedback": ai_feedback
    }
