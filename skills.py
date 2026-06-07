print("skills.py loaded")

SKILL_WEIGHTS = {"python": 5}# =========================
# SOFTWARE ENGINEERING
# =========================

TECH_SKILLS = {
    "python": 5,
    "java": 5,
    "c++": 5,
    "c#": 5,
    "javascript": 5,
    "typescript": 5,
    "react": 4,
    "angular": 4,
    "vue": 4,
    "node": 4,
    "node.js": 4,
    "express": 4,
    "spring": 5,
    "spring boot": 5,
    "django": 4,
    "flask": 4,
    "fastapi": 4,
    "rest api": 4,
    "graphql": 4,
    "microservices": 5,
    "sql": 4,
    "mysql": 4,
    "postgresql": 4,
    "mongodb": 4,
    "redis": 4,
    "git": 3,
    "oop": 4,
    "data structures": 5,
    "algorithms": 5
}

# =========================
# AI / MACHINE LEARNING
# =========================

AI_SKILLS = {
    "machine learning": 5,
    "deep learning": 5,
    "artificial intelligence": 5,
    "data science": 5,
    "nlp": 5,
    "computer vision": 5,
    "tensorflow": 5,
    "pytorch": 5,
    "keras": 4,
    "scikit-learn": 5,
    "hugging face": 5,
    "transformers": 5,
    "llm": 5,
    "rag": 5,
    "langchain": 4,
    "fine tuning": 5,
    "prompt engineering": 4,
    "vector database": 4,
    "embeddings": 4,
    "pandas": 4,
    "numpy": 4,
    "matplotlib": 3,
    "statistics": 5
}

# =========================
# DATA ENGINEERING
# =========================

DATA_SKILLS = {
    "etl": 5,
    "data warehouse": 5,
    "data modeling": 5,
    "airflow": 5,
    "spark": 5,
    "apache spark": 5,
    "hadoop": 5,
    "kafka": 5,
    "databricks": 5,
    "snowflake": 5,
    "bigquery": 5,
    "sql": 5,
    "nosql": 4,
    "python": 4,
    "pyspark": 5
}

# =========================
# DEVOPS / CLOUD
# =========================

DEVOPS_SKILLS = {
    "aws": 5,
    "azure": 5,
    "gcp": 5,
    "docker": 5,
    "kubernetes": 5,
    "terraform": 5,
    "ansible": 4,
    "jenkins": 4,
    "linux": 4,
    "ci/cd": 5,
    "prometheus": 4,
    "grafana": 4,
    "helm": 4,
    "networking": 4,
    "cloud computing": 5
}

# =========================
# HADOOP ADMIN / BIG DATA
# =========================

HADOOP_SKILLS = {
    "hadoop": 5,
    "hdfs": 5,
    "yarn": 5,
    "mapreduce": 5,
    "hive": 4,
    "pig": 4,
    "sqoop": 4,
    "oozie": 4,
    "zookeeper": 4,
    "cloudera": 5,
    "ambari": 4,
    "kerberos": 5,
    "high availability": 5,
    "disaster recovery": 5,
    "capacity planning": 4,
    "cluster management": 5
}

# =========================
# HUMAN RESOURCES
# =========================

HR_SKILLS = {
    "talent acquisition": 5,
    "recruitment": 5,
    "hiring": 5,
    "employee relations": 5,
    "employee engagement": 5,
    "employee experience": 5,
    "onboarding": 4,
    "offboarding": 4,
    "performance management": 5,
    "performance review": 5,
    "workforce planning": 5,
    "strategic workforce planning": 5,
    "employment law": 5,
    "compliance": 5,
    "hris": 5,
    "workday": 4,
    "bamboohr": 4,
    "payroll": 4,
    "benefits administration": 4,
    "benefits": 4,
    "change management": 5,
    "coaching": 4,
    "facilitation": 4,
    "training": 4,
    "diversity": 3,
    "dei": 3,
    "organizational development": 5,
    "data literacy": 5,
    "commercial acumen": 5,
    "technology fluency": 5
}

# =========================
# PROJECT MANAGEMENT
# =========================

PROJECT_MANAGEMENT_SKILLS = {
    "agile": 5,
    "scrum": 5,
    "kanban": 4,
    "jira": 4,
    "stakeholder management": 5,
    "risk management": 5,
    "project planning": 5,
    "resource planning": 4,
    "budgeting": 4,
    "roadmap": 4
}

# =========================
# BUSINESS ANALYST
# =========================

BUSINESS_ANALYST_SKILLS = {
    "business analysis": 5,
    "requirements gathering": 5,
    "stakeholder management": 5,
    "process improvement": 5,
    "documentation": 4,
    "user stories": 4,
    "gap analysis": 5,
    "visio": 3,
    "sql": 4,
    "excel": 4
}

# =========================
# COMBINE EVERYTHING
# =========================

SKILL_WEIGHTS = {}

for category in [
    TECH_SKILLS,
    AI_SKILLS,
    DATA_SKILLS,
    DEVOPS_SKILLS,
    HADOOP_SKILLS,
    HR_SKILLS,
    PROJECT_MANAGEMENT_SKILLS,
    BUSINESS_ANALYST_SKILLS
]:
    SKILL_WEIGHTS.update(category)

print(f"Loaded {len(SKILL_WEIGHTS)} ATS skills")
# =========================
# SKILL ALIASES
# =========================

SKILL_ALIASES = {

    # HR

    "employee experience": [
        "employee relations",
        "employee engagement",
        "employee retention"
    ],

    "technology fluency": [
        "workday",
        "bamboohr",
        "hris"
    ],

    "strategic workforce planning": [
        "recruitment",
        "talent acquisition",
        "hiring"
    ],

    "coaching and facilitation": [
        "training",
        "career development"
    ],

    "change management": [
        "onboarding",
        "organizational development"
    ],

    # Software

    "javascript": ["js"],
    "typescript": ["ts"],
    "node": ["node.js"],

    # AI

    "machine learning": ["ml"],
    "artificial intelligence": ["ai"],
    "natural language processing": ["nlp"],
    "large language model": ["llm"],

    # Data

    "apache spark": ["spark"],

    # DevOps

    "ci/cd": [
        "continuous integration",
        "continuous delivery"
    ]
}