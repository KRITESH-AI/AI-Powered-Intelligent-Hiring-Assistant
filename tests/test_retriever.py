from utils.chunker import chunk_text
from models.retriever import ResumeRetriever

resume = """
John Doe

Skills
Python
TensorFlow
Docker
AWS
SQL
Machine Learning

Projects

AI Hiring Assistant
Built an ATS resume screening system using
Sentence Transformers, Gemini AI and FAISS.

Customer Churn Prediction
Developed an XGBoost model.

Experience

Data Science Intern at ABC Technologies.
Worked on NLP and Deep Learning projects.
"""

chunks = chunk_text(resume)

print(f"Chunks Created: {len(chunks)}")

retriever = ResumeRetriever()

retriever.build_index(chunks)

question = "What projects has the candidate completed?"

print("\nQuestion:")
print(question)

print("\nRetrieved Context:")
print("-" * 60)

context = retriever.get_context(question)

print(context)