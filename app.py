"""
app.py

Main backend pipeline for the
AI-Powered Intelligent Hiring System.
"""

import re

from utils.pdf_parser import extract_text_from_pdf
from utils.chunker import chunk_text
from models.retriever import ResumeRetriever
from preprocessing.cleaner import clean_resume_text
from preprocessing.skill_extractor import (
    extract_skills,
    load_skill_vocabulary,
)

from models.classifier import predict_category
from models.semantic_matcher import semantic_match
from models.scorer import evaluate_candidate

from services.llm_service import generate_candidate_feedback


# -------------------------------------------------------
# Load Skill Vocabulary Once
# -------------------------------------------------------

SKILL_VOCABULARY = load_skill_vocabulary(
    "data/skill_vocabulary.json"
)


# -------------------------------------------------------
# Extract Required Skills
# -------------------------------------------------------

def extract_required_skills(job_description, vocabulary):
    """
    Extract only the Required Skills section
    from the job description.
    """

    pattern = r"required skills(.*?)(preferred skills|qualifications|nice to have|$)"

    match = re.search(
        pattern,
        job_description.lower(),
        re.DOTALL,
    )

    if match:
        required_section = match.group(1)
    else:
        required_section = job_description

    return extract_skills(
        required_section,
        vocabulary,
    )


# -------------------------------------------------------
# Extract Preferred Skills
# -------------------------------------------------------

def extract_preferred_skills(job_description, vocabulary):
    """
    Extract only the Preferred Skills section.
    """

    pattern = r"preferred skills(.*?)(qualifications|nice to have|$)"

    match = re.search(
        pattern,
        job_description.lower(),
        re.DOTALL,
    )

    if match:
        preferred_section = match.group(1)

        return extract_skills(
            preferred_section,
            vocabulary,
        )

    return []


# -------------------------------------------------------
# Resume Evaluation Pipeline
# -------------------------------------------------------

def evaluate_resume(
    uploaded_file,
    job_description,
    gemini_api_key=None,
):
    """
    Complete Resume Evaluation Pipeline.
    """

    # -------------------------------------------------------
    # Step 1 : Extract Resume Text
    # -------------------------------------------------------

    resume_text = extract_text_from_pdf(uploaded_file)

    if not resume_text.strip():
        raise ValueError(
            "Unable to extract text from uploaded resume."
        )

    # -------------------------------------------------------
    # Step 2 : Clean Resume
    # -------------------------------------------------------
    
    cleaned_resume = clean_resume_text(resume_text)

    # -------------------------------------------------------
    # Step 2A : Build Resume Knowledge Base (RAG)
    # -------------------------------------------------------

    resume_chunks = chunk_text(cleaned_resume)

    retriever = ResumeRetriever()

    retriever.build_index(resume_chunks)

    # -------------------------------------------------------
    # Step 3 : Predict Resume Category
    # -------------------------------------------------------

    prediction = predict_category(cleaned_resume)

    predicted_category = prediction["category"]

    category_confidence = prediction["confidence"] * 100

    # -------------------------------------------------------
    # Step 4 : Extract Candidate Skills
    # -------------------------------------------------------

    candidate_skills = extract_skills(
        cleaned_resume,
        SKILL_VOCABULARY,
    )

    # -------------------------------------------------------
    # Step 5 : Extract Required Skills
    # -------------------------------------------------------

    required_skills = extract_required_skills(
        job_description,
        SKILL_VOCABULARY,
    )

    # -------------------------------------------------------
    # Step 6 : Extract Preferred Skills
    # -------------------------------------------------------

    preferred_skills = extract_preferred_skills(
        job_description,
        SKILL_VOCABULARY,
    )

    # -------------------------------------------------------
    # Step 7 : Semantic Similarity
    # -------------------------------------------------------

    semantic_score = semantic_match(
        cleaned_resume,
        job_description,
    )

    semantic_score *= 100

    # -------------------------------------------------------
    # Step 8 : ATS Evaluation
    # -------------------------------------------------------

    evaluation = evaluate_candidate(
        semantic_score=semantic_score,
        category_confidence=category_confidence,
        candidate_skills=candidate_skills,
        required_skills=required_skills,
    )

    # -------------------------------------------------------
    # Step 9 : Gemini Feedback
    # -------------------------------------------------------

    try:

        ai_feedback = generate_candidate_feedback(
            evaluation=evaluation,
            api_key=gemini_api_key,
        )

    except Exception:

        ai_feedback = (
            "AI feedback is temporarily unavailable because "
            "the Gemini service is experiencing high demand."
        )

    # -------------------------------------------------------
    # Step 10 : Return Results
    # -------------------------------------------------------

    return {

        "predicted_category": predicted_category,

        "category_confidence":
            evaluation["category_confidence"],

        "candidate_skills":
            sorted(candidate_skills),

        "required_skills":
            sorted(required_skills),

        "preferred_skills":
            sorted(preferred_skills),

        "semantic_score":
            evaluation["semantic_score"],

        "skill_score":
            evaluation["skill_score"],

        "matched_skills":
            evaluation["matched_skills"],

        "missing_skills":
            evaluation["missing_skills"],

        "final_score":
            evaluation["final_score"],

        "recommendation":
            evaluation["recommendation"],

        "ai_feedback":
            ai_feedback,
        # -----------------------------
        # RAG Components
        # -----------------------------
        "resume_text":
            cleaned_resume,

        "retriever":
            retriever,
    }