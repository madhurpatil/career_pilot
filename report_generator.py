import random


# ================= INTERVIEW QUESTIONS =================
def generate_interview_questions(skills, gaps, job_text):

    questions = []
    job = job_text.lower()

    # Backend
    if "python" in job or "backend" in job:
        questions += [
            "How would you scale a Flask API to 1 million users?",
            "Explain connection pooling in backend systems."
        ]

    # SQL
    if "sql" in skills:
        questions.append("How would you optimize complex SQL JOIN queries?")

    # Docker gap
    if "docker" in gaps:
        questions.append("Explain Docker image layers and caching.")
        questions.append("How would you containerize a production app?")

    # AWS / Cloud
    if "aws" in skills or "cloud" in job:
        questions.append("Difference between EC2, ECS and EKS?")
        questions.append("Design AWS architecture for a web application.")

    # System design gap
    if "system design" in gaps:
        questions.append("Design a system handling 1M concurrent users.")

    # Monitoring gap
    if "monitoring" in gaps:
        questions.append("What production metrics would you monitor?")

    return list(dict.fromkeys(questions))[:6]


# ================= APPLICATION STRATEGY =================
def generate_application_strategy(probability, skills, gaps, job_text):

    strategy = []
    job = job_text.lower()

    if probability >= 75:
        strategy.append("Target funded SaaS startups and product companies.")
        strategy.append("Apply to backend + cloud hybrid roles.")

    elif 60 <= probability < 75:
        strategy.append("Focus on mid-size SaaS and FinTech startups.")
        strategy.append("Strengthen deployment before large-scale companies.")

    else:
        strategy.append("Prioritize internships or entry-level backend roles.")
        strategy.append("Focus 6–8 weeks on strengthening weak areas.")

    if "docker" in gaps:
        strategy.append("Avoid production cloud roles until Docker proficiency improves.")

    if "system design" in gaps:
        strategy.append("Avoid large distributed-system companies temporarily.")

    return strategy


# ================= ROADMAP =================
def generate_roadmap(gaps):

    roadmap = []

    if not gaps:
        roadmap.append("Continue optimizing production readiness and scaling strategies.")
        return roadmap

    if "docker" in gaps:
        roadmap.append("Month 1: Learn Docker & containerize a real backend app.")

    if "monitoring" in gaps:
        roadmap.append("Month 2: Add logging, monitoring & alerting (Prometheus/Grafana).")

    if "system design" in gaps:
        roadmap.append("Month 3: Study system design (scalability, caching, sharding).")

    if len(roadmap) == 0:
        roadmap.append("Strengthen advanced backend deployment skills.")

    return roadmap


# ================= RISK AREAS =================
def generate_risk_summary(gaps):

    if not gaps:
        return ["Profile appears production-balanced."]

    risk_map = {
        "docker": "Limited containerization exposure.",
        "system design": "No measurable large-scale architecture experience.",
        "monitoring": "Production observability experience missing.",
        "ci/cd": "No CI/CD pipeline exposure."
    }

    risks = []

    for g in gaps:
        if g.lower() in risk_map:
            risks.append(risk_map[g.lower()])

    if not risks:
        risks.append("Some deployment/architecture signals are weak.")

    return risks


# ================= FULL REPORT =================
def generate_full_report(
        semantic_data,
        skills,
        gaps,
        salary_data,
        companies,
        job_text):

    probability = semantic_data.get("overall_probability", 0)

    # 🔹 Force non-empty values
    interview_questions = generate_interview_questions(skills, gaps, job_text)
    strategy = generate_application_strategy(probability, skills, gaps, job_text)
    roadmap = generate_roadmap(gaps)
    risks = generate_risk_summary(gaps)

    if not companies:
        companies = ["Zoho", "Juspay", "Chargebee"]

    report = {
        "summary": semantic_data.get("summary", "Profile shows moderate backend alignment."),
        "probabilities": semantic_data,
        "skills": skills if skills else ["No key backend signals detected."],
        "gaps": risks,  # NOTE: now we send processed risk content
        "roadmap": roadmap,
        "salary": salary_data,
        "companies": companies,
        "questions": interview_questions,
        "strategy": strategy
    }

    return report
