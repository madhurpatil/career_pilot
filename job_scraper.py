import requests
from bs4 import BeautifulSoup

def fetch_jobs(job_text):

    job_lower = job_text.lower()

    companies = []

    if "backend" in job_lower:
        companies.extend([
            "Razorpay",
            "CRED",
            "Postman",
            "Freshworks"
        ])

    if "cloud" in job_lower or "aws" in job_lower:
        companies.extend([
            "AWS Partner Startups",
            "Swiggy Tech",
            "Zomato Infra Team"
        ])

    if "python" in job_lower:
        companies.extend([
            "Zoho",
            "Chargebee",
            "Juspay"
        ])

    if not companies:
        companies = [
            "Funded Indian SaaS startups",
            "Remote backend startups",
            "Early-stage product companies"
        ]

    return list(set(companies))
