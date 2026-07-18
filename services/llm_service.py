"""
llm_service.py

Generates AI-powered hiring feedback using
Google Gemini.
"""

import os
import time

from dotenv import load_dotenv
from google import genai

# -------------------------------------------------------
# Load Environment Variables
# -------------------------------------------------------

load_dotenv()

MODEL_NAME = "gemini-3.5-flash"


# -------------------------------------------------------
# Generate AI Feedback
# -------------------------------------------------------

def generate_candidate_feedback(evaluation, api_key=None):
    """
    Generate AI-powered hiring feedback using Google Gemini.

    Parameters
    ----------
    evaluation : dict
        Candidate evaluation dictionary.

    api_key : str, optional
        Gemini API Key. If not provided, the function
        attempts to read GEMINI_API_KEY from .env.
    """

    # -----------------------------------------------
    # Resolve API Key
    # -----------------------------------------------

    if not api_key:
        api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        return (
            "Gemini API key not found.\n\n"
            "Please provide a valid API key in the sidebar "
            "or set GEMINI_API_KEY in your .env file."
        )

    # -----------------------------------------------
    # Initialize Gemini Client
    # -----------------------------------------------

    client = genai.Client(api_key=api_key)

    # -----------------------------------------------
    # Prompt
    # -----------------------------------------------

    prompt = f"""
You are an experienced HR recruiter.

Analyze the following candidate evaluation.

Candidate Evaluation:

{evaluation}

Generate a professional report containing:

1. Candidate Summary
2. Strengths
3. Weaknesses
4. Missing Skills
5. Resume Improvement Suggestions
6. Hiring Recommendation
7. Five Technical Interview Questions
8. Learning Roadmap

Keep the response professional and under 500 words.
"""

    # -----------------------------------------------
    # Retry Logic
    # -----------------------------------------------

    for attempt in range(3):

        try:

            print(f"Sending request to Gemini (Attempt {attempt + 1})")

            response = client.models.generate_content(
                model=MODEL_NAME,
                contents=prompt,
            )

            if response.text:
                return response.text

            return "No response received from Gemini."

        except Exception as e:

            print(f"Attempt {attempt + 1} failed: {e}")

            if attempt < 2:
                time.sleep(3)

    # -----------------------------------------------
    # Fallback
    # -----------------------------------------------

    return (
        "AI feedback is temporarily unavailable because "
        "the Gemini service is experiencing high demand.\n\n"
        "Please try again after a few minutes."
    )