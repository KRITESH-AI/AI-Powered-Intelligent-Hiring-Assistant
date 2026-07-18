"""
semantic_matcher.py

Performs semantic matching between
a resume and a job description using
Sentence Transformer embeddings.
"""

from models.embeddings import (
    get_embedding,
    cosine_score,
)


def semantic_match(resume_text, job_description):
    """
    Compute semantic similarity between
    resume and job description.

    Returns:
        float: similarity score between 0 and 1
    """

    resume_embedding = get_embedding(resume_text)
    jd_embedding = get_embedding(job_description)

    score = cosine_score(resume_embedding, jd_embedding)

    return round(score, 4)


def is_good_match(score, threshold=0.65):
    """
    Determine whether the similarity score
    meets the required threshold.
    """

    return score >= threshold