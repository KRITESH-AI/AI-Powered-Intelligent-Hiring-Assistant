"""
Test Gemini LLM Service
"""

import os

from dotenv import load_dotenv

from services.llm_service import generate_candidate_feedback


# -------------------------------------------------------
# Load Environment Variables
# -------------------------------------------------------

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("⚠ GEMINI_API_KEY not found in .env")
    print("Please add your Gemini API Key before running this test.")
    exit()


# -------------------------------------------------------
# Sample Evaluation
# -------------------------------------------------------

evaluation = {
    "semantic_score": 91.4,
    "skill_score": 88.0,
    "category_confidence": 95.0,
    "matched_skills": [
        "Java",
        "Spring Boot",
        "Docker",
        "AWS",
        "Kubernetes",
    ],
    "missing_skills": [
        "Kafka",
    ],
    "final_score": 91.2,
    "recommendation": "Highly Recommended",
}


# -------------------------------------------------------
# Generate Feedback
# -------------------------------------------------------

print("=" * 80)
print("Generating Gemini Feedback...")
print("=" * 80)

feedback = generate_candidate_feedback(
    evaluation=evaluation,
    api_key=api_key,
)

print("\n")
print("=" * 80)
print("AI FEEDBACK")
print("=" * 80)
print(feedback)