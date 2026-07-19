# 🤖 AI-Powered Intelligent Hiring Assistant

An AI-powered recruitment platform that streamlines the hiring process by combining **Machine Learning**, **Natural Language Processing (NLP)**, **Semantic Search**, **Retrieval-Augmented Generation (RAG)**, and **Google Gemini AI**.

The application evaluates resumes against job descriptions, calculates ATS scores, provides explainable hiring recommendations, and enables recruiters to interact with an intelligent AI Hiring Assistant.

---

## 🌐 Live Demo

**🔗 Streamlit App:**  
https://ai-powered-intelligent-hiring-assistant-awqjvpeyxspn7qn4jovxb4.streamlit.app/

**💻 GitHub Repository:**  
https://github.com/KRITESH-AI/AI-Powered-Intelligent-Hiring-Assistant

---

## ⭐ Project Highlights

- 📄 Resume Parsing from PDF
- 🧠 Machine Learning-based Resume Classification
- 🎯 Candidate Skill Extraction
- 📋 Job Description Skill Analysis
- 📊 ATS Score Calculation
- 🔍 Semantic Resume–Job Description Matching
- ✂️ Intelligent Resume Chunking
- 🧠 FAISS Vector Database
- 🤖 Explainable AI Feedback using Google Gemini
- 💬 RAG-based AI Hiring Assistant
- 📥 Downloadable Candidate Evaluation Report
- ☁️ Deployed on Streamlit Community Cloud

---

# 🏗️ System Architecture

```
                      Resume PDF
                           │
                           ▼
                 Resume Text Extraction
                           │
                           ▼
                  Text Preprocessing
                           │
                           ▼
                      Text Chunking
                           │
                           ▼
         Sentence Transformer Embeddings
                           │
                           ▼
                 FAISS Vector Database
                           │
                           ▼
                   Semantic Retrieval
                           │
         ┌─────────────────┴─────────────────┐
         ▼                                   ▼
 Resume Classification              Skill Extraction
         │                                   │
         └─────────────────┬─────────────────┘
                           ▼
              Semantic Similarity Matching
                           │
                           ▼
                 ATS Score Calculation
                           │
                           ▼
                  Google Gemini AI
                           │
                           ▼
             Explainable AI Feedback
                           │
                           ▼
            RAG-based AI Hiring Assistant
```

---

# 🚀 Features

- 📄 Resume Parsing using PyMuPDF
- 🧠 Resume Classification using Machine Learning
- 🎯 Skill Extraction from Resume
- 📋 Job Description Skill Extraction
- 📊 ATS Score Prediction
- 🔍 Semantic Similarity Matching
- ✂️ Resume Chunking for Efficient Retrieval
- 🧠 FAISS-based Vector Search
- 🤖 AI-generated Resume Feedback
- 💬 Conversational AI Hiring Assistant (RAG)
- 📥 Downloadable Evaluation Report

---

# 🛠️ Tech Stack

## Frontend
- Streamlit

## Programming Language
- Python

## Machine Learning
- Scikit-learn
- Joblib

## NLP & Embeddings
- Sentence Transformers
- Hugging Face Transformers

## Deep Learning
- PyTorch

## Vector Database
- Facebook AI Similarity Search (FAISS)

## Generative AI
- Google Gemini API

## Data Processing
- Pandas
- NumPy

## PDF Processing
- PyMuPDF (fitz)

---

# 📂 Project Structure

```
AI-Powered-Intelligent-Hiring-Assistant/
│
├── streamlit_app.py
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── models/
├── services/
├── utils/
├── classifiers/
├── preprocessing/
├── embeddings/
├── vector_db/
├── data/
└── tests/
```

---

# ⚙️ Installation

## Clone the Repository

```bash
git clone https://github.com/KRITESH-AI/AI-Powered-Intelligent-Hiring-Assistant.git

cd AI-Powered-Intelligent-Hiring-Assistant
```

---

## Create Virtual Environment

### Windows

```bash
python -m venv venv

venv\Scripts\activate
```

### Linux / macOS

```bash
python3 -m venv venv

source venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Configure Gemini API

Create

```
.streamlit/secrets.toml
```

Add

```toml
GEMINI_API_KEY="YOUR_API_KEY"
```

Or enter your API key from the application's sidebar.

---

# ▶️ Run the Application

```bash
streamlit run streamlit_app.py
```

---

# 🔄 Workflow

1. Upload Resume (PDF)
2. Paste Job Description
3. Click **Evaluate Resume**
4. Resume Text Extraction
5. Resume Chunking
6. Generate Sentence Embeddings
7. Store Embeddings in FAISS
8. Perform Semantic Search
9. Resume Classification
10. Skill Extraction
11. Semantic Matching
12. ATS Score Calculation
13. AI Feedback Generation
14. Chat with AI Hiring Assistant
15. Download Evaluation Report

---

# 🤖 AI Pipeline

```
Resume PDF

↓

Extract Resume Text

↓

Preprocess Text

↓

Chunk Resume

↓

Generate Sentence Embeddings

↓

Store in FAISS

↓

Retrieve Relevant Chunks

↓

Google Gemini AI

↓

Resume Evaluation

↓

AI Hiring Assistant
```

---

# 💬 AI Hiring Assistant

The built-in AI assistant uses **Retrieval-Augmented Generation (RAG)** to answer recruiter questions using only the uploaded resume.

### Example Questions

- Summarize this candidate.
- What are the candidate's strengths?
- Which skills are missing?
- Is this candidate suitable for this role?
- Generate five interview questions.
- Recommend resume improvements.
- Explain the ATS score.
- What projects are relevant for this job?

---

# 📊 Evaluation Metrics

The overall ATS score is calculated using:

- Semantic Similarity Score
- Skill Match Percentage
- Resume Classification Confidence

These metrics are combined to generate an overall hiring recommendation.

---

# 📈 Project Output

The application generates:

- ✅ Resume Classification
- ✅ ATS Score
- ✅ Skill Match Percentage
- ✅ Semantic Similarity Score
- ✅ Explainable AI Feedback
- ✅ Candidate Recommendation
- ✅ AI Hiring Assistant Responses
- ✅ Downloadable Evaluation Report

---

# 📸 Screenshots

> Add screenshots after deployment.

- Home Page
- Resume Upload
- Resume Evaluation Dashboard
- ATS Score
- AI Feedback
- AI Hiring Assistant
- Download Report

---

# 🚀 Future Enhancements

- Professional Dashboard UI
- Dark Mode
- Resume Ranking
- Multi-Resume Comparison
- Recruiter Notes
- PDF Report Generation
- Candidate Database
- Email Notifications
- FastAPI Backend
- React Frontend
- AWS / Azure Deployment

---

# 🧰 Technologies Used

- Python
- Streamlit
- Scikit-learn
- Sentence Transformers
- Hugging Face Transformers
- FAISS
- Google Gemini AI
- PyTorch
- Pandas
- NumPy
- PyMuPDF

---

