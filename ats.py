import re
from PyPDF2 import PdfReader
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import streamlit as st

import skills

SKILL_WEIGHTS = skills.SKILL_WEIGHTS
SKILL_ALIASES = skills.SKILL_ALIASES


# =========================
# DOMAIN SKILLS
# =========================

DOMAIN_SKILLS = {
    "software_engineer": {
        "python", "java", "c++", "backend", "frontend",
        "api", "database", "system design", "microservices", "sql"
    },

    "data_scientist": {
        "machine learning", "deep learning", "pandas",
        "numpy", "statistics", "sql", "ai"
    },

    "devops": {
        "docker", "kubernetes", "aws", "ci/cd",
        "jenkins", "terraform", "linux"
    },

    "hr": {
        "recruitment", "hiring", "onboarding",
        "payroll", "talent acquisition"
    },

    "marketing": {
        "seo", "sem", "ads", "branding",
        "social media", "content"
    },

    "mechanical_engineer": {
        "cad", "solidworks", "autocad", "ansys",
        "fea", "thermodynamics"
    },

    "architect": {
        "autocad", "revit", "bim", "sketchup",
        "interior design", "building codes"
    }
}


# =========================
# MODEL
# =========================

@st.cache_resource
def load_model():
    return SentenceTransformer("all-MiniLM-L6-v2")

model = load_model()


# =========================
# CLEANING
# =========================

def clean_text(text):
    text = text.lower()
    text = re.sub(r"\s+", " ", text)
    return text.strip()


# =========================
# FILE READER
# =========================

def extract_text_from_file(uploaded_file):
    text = ""

    if uploaded_file.name.endswith(".pdf"):
        reader = PdfReader(uploaded_file)
        for page in reader.pages:
            if page.extract_text():
                text += page.extract_text()

    elif uploaded_file.name.endswith(".txt"):
        text = uploaded_file.read().decode("utf-8")

    return clean_text(text)


# =========================
# EMBEDDINGS
# =========================

_embedding_cache = {}

def get_embedding(text):
    if text not in _embedding_cache:
        _embedding_cache[text] = model.encode(text)
    return _embedding_cache[text]


def semantic_score(resume, jd):
    r = get_embedding(resume)
    j = get_embedding(jd)
    return max(0, cosine_similarity([r], [j])[0][0] * 100)


# =========================
# ROLE DETECTION
# =========================

def detect_role(jd_text):
    jd_text = jd_text.lower()

    scores = {}

    for role, skills_set in DOMAIN_SKILLS.items():
        scores[role] = sum(1 for s in skills_set if s in jd_text)

    best_role = max(scores, key=scores.get)
    best_score = scores[best_role]
    total = sum(scores.values())

    if total == 0 or best_score == 0:
        return "general", 0.0

    confidence = best_score / total
    return best_role, confidence


# =========================
# SKILL EXTRACTION
# =========================

def extract_skills(text):
    found = set()

    for skill in SKILL_WEIGHTS:
        if skill in text:
            found.add(skill)

    for main, aliases in SKILL_ALIASES.items():
        for a in aliases:
            if a in text:
                found.add(main)

    return found


def extract_jd_skills(jd_text):
    found = set()

    for skills_set in DOMAIN_SKILLS.values():
        for skill in skills_set:
            if skill in jd_text:
                found.add(skill)

    return found


# =========================
# SCORING
# =========================

def skill_score(resume_skills, jd_skills):
    if not jd_skills:
        return 0
    return (len(resume_skills & jd_skills) / len(jd_skills)) * 100


def keyword_score(resume, jd, jd_skills):
    r_words = set(resume.split())
    j_words = set(jd.split()) & jd_skills

    if not j_words:
        return 0

    return len(r_words & j_words) / len(j_words) * 100


def importance_bonus(resume_skills, jd_skills):
    return min(sum(SKILL_WEIGHTS.get(s, 1) for s in resume_skills & jd_skills), 20)


# =========================
# HUMAN READABLE ENGINE ⭐ NEW
# =========================

def generate_explanation(resume_skills, jd_skills, breakdown, role, confidence):

    matched = resume_skills & jd_skills
    missing = jd_skills - resume_skills

    explanation = []

    # ROLE INFO
    if role == "general":
        explanation.append("Role detected: General (low confidence in specific domain)")
    else:
        explanation.append(f"Role detected: {role} (confidence: {confidence:.2f})")

    # MATCHED SKILLS
    if matched:
        explanation.append(
            "Matched skills: " + ", ".join(sorted(matched))
        )
    else:
        explanation.append("No strong skill matches found")

    # MISSING SKILLS
    if missing:
        explanation.append(
            "Missing important skills: " + ", ".join(sorted(list(missing))[:6])
        )

    # SEMANTIC INTERPRETATION
    sem = breakdown["semantic"]

    if sem >= 80:
        explanation.append("Strong overall relevance to job description")
    elif sem >= 60:
        explanation.append("Moderate relevance to job description")
    else:
        explanation.append("Low relevance to job description")

    # FINAL NUMBERS
    explanation.append(f"Semantic Score: {sem:.2f}")
    explanation.append(f"Skill Score: {breakdown['skill']:.2f}")
    explanation.append(f"Keyword Score: {breakdown['keyword']:.2f}")

    return explanation


# =========================
# MATCH ENGINE
# =========================

def match_resume(resume_text, jd_text):

    resume_text = clean_text(resume_text)
    jd_text = clean_text(jd_text)

    role, confidence = detect_role(jd_text)

    sem = semantic_score(resume_text, jd_text)

    resume_skills = extract_skills(resume_text)
    jd_skills = extract_jd_skills(jd_text)

    # safe filtering
    if role != "general" and confidence >= 0.3:
        jd_skills = jd_skills & DOMAIN_SKILLS.get(role, jd_skills)

    skill = skill_score(resume_skills, jd_skills)
    keyword = keyword_score(resume_text, jd_text, jd_skills)
    bonus = importance_bonus(resume_skills, jd_skills)

    final_score = (
        0.50 * sem +
        0.30 * skill +
        0.15 * keyword +
        0.05 * bonus
    )

    # small stability boost
    if sem > 80:
        final_score += 3

    breakdown = {
        "semantic": round(sem, 2),
        "skill": round(skill, 2),
        "keyword": round(keyword, 2),
        "bonus": round(bonus, 2),
        "role": role,
        "confidence": round(confidence, 2),
        "matched_skills": list(resume_skills & jd_skills)
    }

    explanation = generate_explanation(
        resume_skills,
        jd_skills,
        breakdown,
        role,
        confidence
    )

    return round(final_score, 2), breakdown, explanation


# =========================
# STATUS
# =========================

def get_status(score):
    if score >= 80:
        return "Strong Match"
    elif score >= 60:
        return "Good Match"
    elif score >= 40:
        return "Partial Match"
    return "Weak Match"


# =========================
# PIPELINE
# =========================

def process_resumes(uploaded_files, jd_text):

    results = []

    for file in uploaded_files:

        resume_text = extract_text_from_file(file)

        score, breakdown, explanation = match_resume(resume_text, jd_text)

        results.append({
            "Resume": file.name,
            "Score": score,
            "Status": get_status(score),

            "Semantic Score": breakdown["semantic"],
            "Skill Score": breakdown["skill"],
            "Keyword Score": breakdown["keyword"],
            "Bonus": breakdown["bonus"],

            "Role": breakdown["role"],
            "Confidence": breakdown["confidence"],
            "Matched Skills": ", ".join(breakdown["matched_skills"]),
            "Explanation": "\n".join(explanation)
        })

    results.sort(key=lambda x: x["Score"], reverse=True)

    for i, r in enumerate(results, start=1):
        r["Rank"] = i

    return results