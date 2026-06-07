import re
from PyPDF2 import PdfReader
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import skills

SKILL_WEIGHTS = skills.SKILL_WEIGHTS
SKILL_ALIASES = skills.SKILL_ALIASES


# =========================
# SEMANTIC MODEL
# =====i====================

model = SentenceTransformer("all-MiniLM-L6-v2")

# =========================
# STOPWORDS
# =========================

STOPWORDS = {
    "the", "and", "or", "with", "for", "from",
    "into", "that", "this", "have", "has",
    "been", "were", "was", "are", "will",
    "their", "they", "them", "his", "her",
    "our", "your", "about", "over", "under",
    "within", "across", "through", "using",
    "years", "year", "experience", "responsible",
    "ability", "skills", "knowledge", "work"
}

# =========================
# EMBEDDING CACHE
# =========================

_embedding_cache = {}

# =========================
# CLEAN TEXT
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
            page_text = page.extract_text()

            if page_text:
                text += page_text

    elif uploaded_file.name.endswith(".txt"):

        text = uploaded_file.read().decode("utf-8")

    return clean_text(text)

# =========================
# EMBEDDINGS
# =========================

def get_embedding(text):

    if text not in _embedding_cache:
        _embedding_cache[text] = model.encode(text)

    return _embedding_cache[text]

# =========================
# SEMANTIC SCORE
# =========================

def semantic_score(resume, jd):

    r = get_embedding(resume)
    j = get_embedding(jd)

    score = cosine_similarity([r], [j])[0][0]

    return max(0, score * 100)

# =========================
# KEYWORD SCORE
# =========================

def keyword_score(resume, jd):

    r_words = {
        w for w in resume.split()
        if len(w) > 2 and w not in STOPWORDS
    }

    j_words = {
        w for w in jd.split()
        if len(w) > 2 and w not in STOPWORDS
    }

    if not j_words:
        return 0

    matches = r_words & j_words

    return (len(matches) / len(j_words)) * 100

# =========================
# SAFE SKILL MATCH
# =========================

def contains_skill(text, skill):
    return skill.lower() in text.lower()
# =========================
# SKILL EXTRACTION
# =========================

def extract_skills(text):

    text = text.lower()

    found = set()

    # Exact skills

    for skill in SKILL_WEIGHTS:

        if contains_skill(text, skill):
            found.add(skill)

    # Alias skills

    for main_skill, aliases in SKILL_ALIASES.items():

        if main_skill in found:
            continue

        for alias in aliases:

            if contains_skill(text, alias):
                found.add(main_skill)
                break

    return found

def extract_jd_skills(jd_text):

    jd_text = jd_text.lower()

    found = set()

    for skill in SKILL_WEIGHTS:

        if contains_skill(jd_text, skill):
            found.add(skill)

    return found

# =========================
# SKILL SCORE
# =========================

def skill_score(resume_skills, jd_skills):

    if not jd_skills:
        return 0

    matched = resume_skills & jd_skills

    return (len(matched) / len(jd_skills)) * 100

# =========================
# IMPORTANCE BONUS
# =========================

def importance_bonus(resume_skills, jd_skills):

    bonus = 0

    for skill in jd_skills:

        if skill in resume_skills:
            bonus += SKILL_WEIGHTS.get(skill, 1)

    return min(bonus, 20)

# =========================
# EXPLANATION ENGINE
# =========================

def generate_explanation(
    resume_skills,
    jd_skills,
    breakdown
):

    explanation = []

    matched = resume_skills & jd_skills
    missing = jd_skills - resume_skills

    if matched:
        explanation.append(
            "Matched skills: " +
            ", ".join(sorted(matched))
        )

    if missing:
        explanation.append(
            "Missing skills: " +
            ", ".join(sorted(list(missing))[:5])
        )

    sem = breakdown["semantic"]

    if sem >= 75:
        explanation.append(
            "Strong semantic alignment with JD"
        )

    elif sem >= 60:
        explanation.append(
            "Moderate semantic alignment with JD"
        )

    else:
        explanation.append(
            "Low semantic alignment with JD"
        )

    explanation.append(
        f"Semantic Score: {breakdown['semantic']:.2f}"
    )

    explanation.append(
        f"Skill Score: {breakdown['skill']:.2f}"
    )

    return explanation

# =========================
# MATCH ENGINE
# =========================

def match_resume(resume_text, jd_text):

    resume_text = clean_text(resume_text)
    jd_text = clean_text(jd_text)

    sem = semantic_score(
        resume_text,
        jd_text
    )

    key = keyword_score(
        resume_text,
        jd_text
    )

    resume_skills = extract_skills(
        resume_text
    )

    jd_skills = extract_jd_skills(
        jd_text
    )

    skill = skill_score(
        resume_skills,
        jd_skills
    )

    bonus = importance_bonus(
        resume_skills,
        jd_skills
    )

    final_score = (
        0.50 * sem +
        0.25 * skill +
        0.15 * key +
        0.10 * bonus
    )

    matched_skills = list(
        resume_skills & jd_skills
    )

    breakdown = {
        "semantic": round(sem, 2),
        "keyword": round(key, 2),
        "skill": round(skill, 2),
        "bonus": round(bonus, 2),
        "matched_skills": matched_skills
    }

    breakdown["explanation"] = generate_explanation(
        resume_skills,
        jd_skills,
        breakdown
    )

    return round(final_score, 2), breakdown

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

    else:
        return "Weak Match"

# =========================
# MAIN PIPELINE
# =========================

def process_resumes(uploaded_files, jd_text):

    results = []

    jd_skills = extract_jd_skills(jd_text)

    for file in uploaded_files:

        resume_text = extract_text_from_file(file)

        score, breakdown = match_resume(
            resume_text,
            jd_text
        )

        matched = breakdown["matched_skills"]

        resume_skills = extract_skills(resume_text)

        missing_skills = list(
            jd_skills - resume_skills
        )

        results.append({
            "Resume": file.name,
            "Score": round(score, 2),
            "Status": get_status(score),

            "Matched Skills":
                ", ".join(sorted(matched))
                if matched else "None",

            "Missing Skills":
                ", ".join(sorted(missing_skills))
                if missing_skills else "None",

            "Match Count": len(matched),

            "Missing Count": len(missing_skills),

            "Semantic Score":
                breakdown["semantic"],

            "Skill Score":
                breakdown["skill"],

            "Keyword Score":
                breakdown["keyword"],

            "Bonus":
                breakdown["bonus"]
        })

    results.sort(
        key=lambda x: x["Score"],
        reverse=True
    )

    for i, row in enumerate(results, start=1):
        row["Rank"] = i

    return results