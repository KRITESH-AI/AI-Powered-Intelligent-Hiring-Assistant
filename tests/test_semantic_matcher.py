from models.semantic_matcher import (
    semantic_match,
    is_good_match,
)

resume = """
Experienced Java Developer.

Spring Boot
REST APIs
Docker
AWS
Kubernetes
Microservices
"""

job_description = """
We are looking for a Backend Java Developer
with experience in Spring Boot,
Docker,
AWS,
REST APIs,
and Kubernetes.
"""

score = semantic_match(
    resume,
    job_description,
)

print("=" * 50)
print("Semantic Similarity")
print("=" * 50)
print(score)

print()

print("=" * 50)
print("Good Match?")
print("=" * 50)
print(is_good_match(score))