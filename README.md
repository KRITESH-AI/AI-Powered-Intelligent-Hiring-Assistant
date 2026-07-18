# 🤖 AI Intelligent Hiring Assistant

An AI-powered recruitment platform that streamlines the hiring process by combining **Machine Learning**, **Natural Language Processing (NLP)**, **Semantic Search**, **Retrieval-Augmented Generation (RAG)**, and **Google Gemini AI**. The application evaluates resumes against job descriptions, calculates ATS scores, provides explainable hiring recommendations, and enables recruiters to interact with an intelligent AI Hiring Assistant.

---

## 🚀 Features

- 📄 Resume Parsing from PDF
- 🧠 Resume Classification using Machine Learning
- 🎯 Candidate Skill Extraction
- 📋 Job Description Skill Analysis
- 📊 ATS Score Calculation
- 🔍 Semantic Similarity Matching
- 🤖 AI-Powered Resume Feedback using Google Gemini
- 💬 AI Hiring Assistant (RAG-based Chat)
- 📥 Downloadable Candidate Evaluation Report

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
         ┌─────────────┴─────────────┐
         ▼                           ▼
 Resume Classification       Skill Extraction
         │                           │
         └─────────────┬─────────────┘
                       ▼
            Semantic Similarity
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
         (Sentence Transformers + FAISS)
```

---

# 🛠️ Tech Stack

### Frontend
- Streamlit

### Programming Language
- Python

### Machine Learning
- Scikit-learn
- Joblib

### NLP
- Sentence Transformers
- Transformers

### Deep Learning
- PyTorch

### Vector Database
- FAISS

### Generative AI
- Google Gemini API

### Data Processing
- Pandas
- NumPy

### PDF Processing
- PyMuPDF (fitz)

---

# 📂 Project Structure

```
AI-Intelligent-Hiring-Assistant/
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
├── embeddings/
├── vector_db/
├── data/
└── tests/
```

---

# ⚙️ Installation

## Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/AI-Intelligent-Hiring-Assistant.git

cd AI-Intelligent-Hiring-Assistant
```

## Create a Virtual Environment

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

## Install Dependencies

```bash
pip install -r requirements.txt
```

## Configure Gemini API Key

Create:

```
.streamlit/secrets.toml
```

Add:

```toml
GEMINI_API_KEY="YOUR_API_KEY"
```

Or enter the API key from the application's sidebar.

---

# ▶️ Run the Application

```bash
streamlit run streamlit_app.py
```

---

# 📖 Workflow

1. Upload a Resume (PDF)
2. Paste the Job Description
3. Click **Evaluate Resume**
4. The application performs:
   - Resume Parsing
   - Resume Classification
   - Skill Extraction
   - Semantic Matching
   - ATS Score Calculation
   - AI Feedback Generation
5. Interact with the **AI Hiring Assistant**
6. Download the evaluation report

---

# 💬 AI Hiring Assistant

The built-in AI assistant uses **Retrieval-Augmented Generation (RAG)** to answer recruiter questions using only the uploaded resume.

### Example Conversation

**👤 Recruiter**

- Summarize this candidate.
- What are the candidate's strengths?
- What skills are missing?
- Is this candidate suitable for this role?
- Generate five interview questions.
- Recommend improvements for this resume.

**🤖 Assistant**

- The candidate demonstrates strong proficiency in Python, Machine Learning, Deep Learning, and SQL.
- Based on the resume and job description, the ATS score indicates a good overall match.
- Missing skills include Docker, Kubernetes, AWS, and FastAPI.
- The candidate is recommended for further technical interviews due to strong project experience and relevant technical skills.

---

# 📊 Evaluation Metrics

The overall ATS score is calculated using:

- Semantic Similarity
- Skill Match Percentage
- Resume Classification Confidence

These metrics are combined to generate an overall hiring recommendation.

---

# 📈 Future Enhancements

- Professional Dashboard UI
- Dark Mode
- Resume Ranking
- Candidate History
- Multi-Resume Comparison
- Recruiter Notes
- PDF Report Generation
- Database Integration
- Email Notifications
- React + FastAPI Version
- Cloud Deployment (AWS / Azure / GCP)

---

# 📸 Screenshots

> Add screenshots after deployment.

- Home Page
- Resume Evaluation Dashboard
- ATS Score
- AI Feedback
- AI Hiring Assistant

---

# 🧰 Technologies Used

- Python
- Streamlit
- Scikit-learn
- Sentence Transformers
- FAISS
- Google Gemini AI
- PyTorch
- Pandas
- NumPy
- PyMuPDF

---
