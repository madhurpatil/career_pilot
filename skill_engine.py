import re

KNOWN_SKILLS = [
    "python", "flask", "django", "fastapi", "rest api",
    "sql", "mysql", "postgres",
    "docker", "aws", "ec2", "s3",
    "ci/cd", "github actions",
    "system design", "redis"
]


def detect_skills(resume_text):
    resume_text = resume_text.lower()

    return [
        skill for skill in KNOWN_SKILLS
        if skill in resume_text
    ]


def detect_gaps(detected_skills, job_text):

    job_text = job_text.lower()
    required = []

    if "backend" in job_text:
        required += ["flask", "sql", "docker"]

    if "cloud" in job_text or "aws" in job_text:
        required += ["aws", "docker"]

    if "system" in job_text:
        required += ["system design"]

    if "ci" in job_text or "devops" in job_text:
        required += ["ci/cd"]

    return list(set(required) - set(detected_skills))
