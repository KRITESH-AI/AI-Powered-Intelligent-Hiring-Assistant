from preprocessing.skill_extractor import (
    load_skill_vocabulary,
    extract_skills
)

vocabulary = load_skill_vocabulary("data/skill_vocabulary.json")

sample_resume = """
Experienced Java Developer with Spring Boot,
Docker, AWS, Kubernetes, Git, SQL and MySQL.

Worked on REST APIs and Azure cloud.
"""

skills = extract_skills(sample_resume, vocabulary)

print("=" * 50)
print("Extracted Skills")
print("=" * 50)

for skill in skills:
    print(skill)