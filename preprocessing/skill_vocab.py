import json
import re

from preprocessing.cleaner import load_and_clean_dataset


def normalize_skill(skill):
    """Normalize a skill string."""
    skill = skill.lower().strip()
    skill = re.sub(r"\s+", " ", skill)
    return skill


def build_skill_vocabulary(dataset_path):
    """Build skill vocabulary using only Synthetic resumes."""

    df = load_and_clean_dataset(dataset_path)

    # Use only Synthetic resumes
    df = df[df["Source"] == "Synthetic"]

    vocabulary = set()

    for skills in df["Skills"].dropna():

        for skill in str(skills).split(","):

            skill = normalize_skill(skill)

            if len(skill) >= 2:
                vocabulary.add(skill)

    return sorted(vocabulary)


def save_vocabulary(vocabulary, output_path):
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(vocabulary, f, indent=4)


def main():

    dataset = "data/resumes_dataset.jsonl"
    output = "data/skill_vocabulary.json"

    vocab = build_skill_vocabulary(dataset)

    save_vocabulary(vocab, output)

    print("=" * 50)
    print("Vocabulary Created Successfully")
    print("=" * 50)
    print(f"Total Skills: {len(vocab)}")
    print(vocab[:20])


if __name__ == "__main__":
    main()