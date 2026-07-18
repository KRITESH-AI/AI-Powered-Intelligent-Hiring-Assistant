"""
skill_extractor.py

Extract skills from resume or job description
using the generated skill vocabulary.
"""

import json
import re


def load_skill_vocabulary(vocab_path: str):
    """
    Load skill vocabulary from JSON file.
    """
    with open(vocab_path, "r", encoding="utf-8") as f:
        return json.load(f)


def preprocess_text(text: str) -> str:
    """
    Normalize text before skill matching.
    """
    if not text:
        return ""

    text = text.lower()
    text = re.sub(r"\s+", " ", text.strip())

    return text


def extract_skills(text: str, vocabulary: list):
    """
    Extract skills from text.
    """

    text = preprocess_text(text)

    if not text:
        return []

    extracted_skills = set()

    for skill in vocabulary:

        pattern = r"\b" + re.escape(skill) + r"\b"

        if re.search(pattern, text):
            extracted_skills.add(skill)

    return sorted(extracted_skills)