"""
scorer.py

Calculates the overall candidate score by combining:

1. Semantic Similarity
2. Skill Match
3. Category Confidence

Project:
AI-Powered Intelligent Hiring System
"""

# -----------------------------
# Score Weights
# -----------------------------

SEMANTIC_WEIGHT = 0.50
SKILL_WEIGHT = 0.40
CATEGORY_WEIGHT = 0.10


# -----------------------------
# Skill Match
# -----------------------------

def calculate_skill_match(candidate_skills, required_skills):
    """
    Calculate percentage of required skills matched.
    """

    candidate_set = set(skill.lower() for skill in candidate_skills)
    required_set = set(skill.lower() for skill in required_skills)

    if not required_set:
        return 100.0, [], []

    matched_skills = sorted(candidate_set & required_set)
    missing_skills = sorted(required_set - candidate_set)

    skill_score = (len(matched_skills) / len(required_set)) * 100

    return (
        round(skill_score, 2),
        matched_skills,
        missing_skills,
    )


# -----------------------------
# Final Score
# -----------------------------

def calculate_final_score(
    semantic_score,
    skill_score,
    category_confidence,
):
    """
    Calculate weighted final score.
    All inputs should already be percentages (0–100).
    """

    score = (
        semantic_score * SEMANTIC_WEIGHT
        + skill_score * SKILL_WEIGHT
        + category_confidence * CATEGORY_WEIGHT
    )

    return round(score, 2)


# -----------------------------
# Hiring Recommendation
# -----------------------------

def hiring_recommendation(score):
    """
    Generate hiring recommendation.

    Score is already between 0 and 100.
    """

    if score >= 85:
        return "Highly Recommended"

    elif score >= 70:
        return "Recommended"

    elif score >= 55:
        return "Consider"

    else:
        return "Not Recommended"


# -----------------------------
# Candidate Evaluation
# -----------------------------

def evaluate_candidate(
    semantic_score,
    category_confidence,
    candidate_skills,
    required_skills,
):
    """
    Complete candidate evaluation.

    Parameters
    ----------
    semantic_score : float
        Semantic similarity percentage (0–100)

    category_confidence : float
        Classifier confidence percentage (0–100)

    candidate_skills : list
        Skills extracted from resume

    required_skills : list
        Skills extracted from job description

    Returns
    -------
    dict
        Complete evaluation results.
    """

    # Skill Match
    skill_score, matched_skills, missing_skills = calculate_skill_match(
        candidate_skills,
        required_skills,
    )

    # Final Weighted Score
    final_score = calculate_final_score(
        semantic_score,
        skill_score,
        category_confidence,
    )

    # Recommendation
    recommendation = hiring_recommendation(final_score)

    return {
        "semantic_score": round(semantic_score, 2),
        "skill_score": round(skill_score, 2),
        "category_confidence": round(category_confidence, 2),
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "final_score": round(final_score, 2),
        "recommendation": recommendation,
    }