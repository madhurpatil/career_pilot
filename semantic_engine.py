from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

def semantic_score(resume_text, job_text):

    vectorizer = TfidfVectorizer(stop_words="english")
    tfidf_matrix = vectorizer.fit_transform([resume_text, job_text])

    similarity = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])[0][0]

    base_score = round(similarity * 100)

    # Intelligent weighted breakdown
    backend_strength = min(95, base_score + 10)
    cloud_readiness = max(30, base_score - 15)
    system_design = max(35, base_score - 20)

    overall_probability = round(
        (backend_strength * 0.4 +
         cloud_readiness * 0.3 +
         system_design * 0.3)
    )

    return {
        "technical_fit": base_score,
        "backend_strength": backend_strength,
        "cloud_readiness": cloud_readiness,
        "system_design": system_design,
        "overall_probability": overall_probability
    }
