"""
classifier.py

Predicts the resume category using the trained
TF-IDF + Logistic Regression classifier.
"""

import os
import joblib

# -------------------------------------------------
# Paths
# -------------------------------------------------
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

ARTIFACTS_DIR = os.path.join(BASE_DIR, "artifacts")

CLASSIFIER_PATH = os.path.join(ARTIFACTS_DIR, "classifier.pkl")
VECTORIZER_PATH = os.path.join(ARTIFACTS_DIR, "vectorizer.pkl")
LABEL_ENCODER_PATH = os.path.join(ARTIFACTS_DIR, "label_encoder.pkl")

# -------------------------------------------------
# Load trained artifacts only once
# -------------------------------------------------
classifier = joblib.load(CLASSIFIER_PATH)
vectorizer = joblib.load(VECTORIZER_PATH)
label_encoder = joblib.load(LABEL_ENCODER_PATH)


def predict_category(resume_text: str):
    """
    Predict the resume category and confidence.

    Args:
        resume_text (str): Cleaned resume text

    Returns:
        dict:
        {
            "category": "...",
            "confidence": 0.95
        }
    """

    if not resume_text:
        return {
            "category": "Unknown",
            "confidence": 0.0
        }

    # Convert text into TF-IDF features
    text_vector = vectorizer.transform([resume_text])

    # Predict category
    prediction = classifier.predict(text_vector)[0]

    # Predict probabilities
    probabilities = classifier.predict_proba(text_vector)[0]

    confidence = float(max(probabilities))

    # Decode category label
    category = label_encoder.inverse_transform([prediction])[0]

    return {
        "category": category,
        "confidence": round(confidence, 4)
    }