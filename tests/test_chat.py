import os

from dotenv import load_dotenv

from utils.chunker import chunk_text
from models.retriever import ResumeRetriever
from services.chat_service import HiringChatService

load_dotenv()

resume = """
John Doe

Skills
Python
TensorFlow
Docker
AWS
SQL

Projects

AI Hiring Assistant

Built an ATS Resume Screening System
using Sentence Transformers,
Gemini AI,
FAISS,
Streamlit.

Customer Churn Prediction

Built an XGBoost model
with 94% accuracy.

Experience

Data Science Intern
Worked on NLP
and Machine Learning.
"""

chunks = chunk_text(resume)

retriever = ResumeRetriever()

retriever.build_index(chunks)

chat = HiringChatService(
    retriever=retriever,
    api_key=os.getenv("GEMINI_API_KEY"),
)

answer = chat.ask(
    "What projects has the candidate completed?"
)

print(answer)