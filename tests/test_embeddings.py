from models.embeddings import (
    get_embedding,
    get_embeddings,
    cosine_score
)

resume = """
Experienced Java Developer with Spring Boot,
Docker, AWS and Kubernetes.
"""

job = """
Looking for a Backend Java Engineer
with Docker, Kubernetes and AWS experience.
"""

resume_embedding = get_embedding(resume)
job_embedding = get_embedding(job)

print("=" * 50)
print("Embedding Shape")
print("=" * 50)
print(resume_embedding.shape)

print()

print("=" * 50)
print("Cosine Similarity")
print("=" * 50)
print(f"{cosine_score(resume_embedding, job_embedding):.4f}")

print()

batch = get_embeddings([resume, job])

print("=" * 50)
print("Batch Shape")
print("=" * 50)
print(batch.shape)