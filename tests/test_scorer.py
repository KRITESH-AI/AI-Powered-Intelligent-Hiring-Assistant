from models.scorer import evaluate_candidate

candidate_skills = [
    "Python",
    "Machine Learning",
    "SQL",
    "Docker",
    "AWS",
    "Git",
]

required_skills = [
    "Python",
    "Machine Learning",
    "Deep Learning",
    "SQL",
    "Docker",
    "Kubernetes",
]

result = evaluate_candidate(
    semantic_score=0.82,
    category_confidence=0.90,
    candidate_skills=candidate_skills,
    required_skills=required_skills,
)

print("=" * 60)
print("Candidate Evaluation")
print("=" * 60)

for key, value in result.items():
    print(f"{key}: {value}")