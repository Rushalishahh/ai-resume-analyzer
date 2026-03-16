from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from typing import List

from skill_extractor import extract_skills


def calculate_match_score(resume_text: str, job_description: str):

    if not resume_text or not job_description:
        return 0.0

    documents = [resume_text, job_description]

    vectorizer = TfidfVectorizer(stop_words="english")

    tfidf_matrix = vectorizer.fit_transform(documents)

    similarity = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])

    score = similarity[0][0] * 100

    return round(score, 2)


def get_missing_skills(resume_skills: List[str], job_description: str):

    required_skills = extract_skills(job_description)

    resume_lower = {s.lower() for s in resume_skills}
    required_lower = {s.lower() for s in required_skills}

    missing_lower = required_lower - resume_lower

    missing = [s for s in required_skills if s.lower() in missing_lower]

    return missing

