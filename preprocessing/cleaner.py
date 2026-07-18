"""
cleaner.py

Loads the resume dataset and performs basic text preprocessing.
"""

import re
import pandas as pd

# Required columns
REQUIRED_COLUMNS = [
    "ResumeID",
    "Category",
    "Name",
    "Email",
    "Phone",
    "Location",
    "Summary",
    "Skills",
    "Experience",
    "Education",
    "Text",
    "Source",
]


def clean_resume_text(text: str) -> str:
    """
    Clean resume text while preserving technical keywords.
    """

    if pd.isna(text):
        return ""

    text = str(text)

    # Lowercase
    text = text.lower()

    # Remove email addresses
    text = re.sub(r"\S+@\S+", " ", text)

    # Remove URLs
    text = re.sub(r"http\S+|www\S+", " ", text)

    # Remove phone numbers
    text = re.sub(r"\+?\d[\d\s\-()]{8,}\d", " ", text)

    # Keep only letters, numbers and common programming symbols
    text = re.sub(r"[^a-z0-9+#./ ]", " ", text)

    # Remove extra spaces
    text = re.sub(r"\s+", " ", text).strip()

    return text


def load_and_clean_dataset(file_path: str) -> pd.DataFrame:
    """
    Load the dataset and clean the resume text.
    """

    df = pd.read_json(file_path, lines=True)

    # Validate schema
    missing = [
        col for col in REQUIRED_COLUMNS
        if col not in df.columns
    ]

    if missing:
        raise ValueError(f"Missing columns: {missing}")

    # Remove duplicates
    df = df.drop_duplicates(subset="ResumeID").reset_index(drop=True)

    # Clean resume text
    df["Clean_Text"] = df["Text"].apply(clean_resume_text)

    return df