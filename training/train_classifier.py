"""
Train Resume Category Classifier

This script:
1. Loads the resume dataset
2. Cleans resume text
3. Splits data into train/test
4. Trains a TF-IDF + Logistic Regression classifier
5. Evaluates the model
6. Saves trained artifacts
"""

import os
import joblib
import numpy as np
import pandas as pd

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
)
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder

from preprocessing.cleaner import load_and_clean_dataset


# --------------------------------------------------------
# Dataset Path
# --------------------------------------------------------

DATASET_PATH = "data/resumes_dataset.jsonl"

# --------------------------------------------------------
# Load Dataset
# --------------------------------------------------------

print("=" * 60)
print("Loading Dataset...")
print("=" * 60)

df = load_and_clean_dataset(DATASET_PATH)

X = df["Clean_Text"]
y = df["Category"]

print(f"Total Samples : {len(df)}")

# --------------------------------------------------------
# Encode Labels
# --------------------------------------------------------

label_encoder = LabelEncoder()

y_encoded = label_encoder.fit_transform(y)

# --------------------------------------------------------
# Train/Test Split
# --------------------------------------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y_encoded,
    test_size=0.20,
    random_state=42,
    stratify=y_encoded,
)

print(f"Training Samples : {len(X_train)}")
print(f"Testing Samples  : {len(X_test)}")

# --------------------------------------------------------
# TF-IDF Vectorizer
# --------------------------------------------------------

print("\nCreating TF-IDF Features...")

vectorizer = TfidfVectorizer(
    max_features=5000,
    ngram_range=(1, 2),
    stop_words="english",
)

X_train_vec = vectorizer.fit_transform(X_train)
X_test_vec = vectorizer.transform(X_test)

# --------------------------------------------------------
# Train Classifier
# --------------------------------------------------------

print("Training Logistic Regression...")

classifier = LogisticRegression(
    max_iter=1000,
    random_state=42,
)

classifier.fit(X_train_vec, y_train)

# --------------------------------------------------------
# Evaluation
# --------------------------------------------------------

print("\nEvaluating Model...")

y_pred = classifier.predict(X_test_vec)

accuracy = accuracy_score(y_test, y_pred)

print("\n" + "=" * 60)
print("MODEL PERFORMANCE")
print("=" * 60)

print(f"Accuracy : {accuracy:.4f}")

report = classification_report(
    y_test,
    y_pred,
    target_names=label_encoder.classes_,
    digits=4,
    output_dict=True,
)

print(f"Macro Precision : {report['macro avg']['precision']:.4f}")
print(f"Macro Recall    : {report['macro avg']['recall']:.4f}")
print(f"Macro F1 Score  : {report['macro avg']['f1-score']:.4f}")

print("\nClassification Report\n")

print(
    classification_report(
        y_test,
        y_pred,
        target_names=label_encoder.classes_,
        digits=4,
    )
)

# --------------------------------------------------------
# Top Confused Classes
# --------------------------------------------------------

cm = confusion_matrix(y_test, y_pred)

labels = label_encoder.classes_

confusions = []

for i in range(len(labels)):
    for j in range(len(labels)):
        if i != j and cm[i, j] > 0:
            confusions.append(
                (
                    cm[i, j],
                    labels[i],
                    labels[j],
                )
            )

confusions.sort(reverse=True)

print("\n" + "=" * 60)
print("TOP 5 CONFUSED CATEGORY PAIRS")
print("=" * 60)

if confusions:

    for count, actual, predicted in confusions[:5]:

        print(
            f"{actual}  -->  {predicted} : {count}"
        )

else:

    print("No major confusions found.")

# --------------------------------------------------------
# Save Artifacts
# --------------------------------------------------------

print("\nSaving Artifacts...")

os.makedirs("artifacts", exist_ok=True)

joblib.dump(classifier, "artifacts/classifier.pkl")
joblib.dump(vectorizer, "artifacts/vectorizer.pkl")
joblib.dump(label_encoder, "artifacts/label_encoder.pkl")

print("\n" + "=" * 60)
print("TRAINING COMPLETED SUCCESSFULLY")
print("=" * 60)

print("Saved:")
print("✔ classifier.pkl")
print("✔ vectorizer.pkl")
print("✔ label_encoder.pkl")