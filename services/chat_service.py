"""
Chat Service for AI Hiring Assistant.

Uses:
- Resume Retriever (FAISS)
- Gemini
- Job Description
"""

from google import genai


class HiringChatService:

    def __init__(self, retriever, api_key: str):

        self.retriever = retriever

        self.client = genai.Client(api_key=api_key)

    def ask(
        self,
        question: str,
        job_description: str = "",
        top_k: int = 3,
    ) -> str:

        # Retrieve relevant resume chunks
        context = self.retriever.get_context(
            question,
            top_k=top_k,
        )

        if not context.strip():
            context = "No relevant resume information found."

        prompt = f"""
You are an expert AI Hiring Assistant.

Your job is to answer questions ONLY using the candidate's resume
and the supplied job description.

If the answer is not present,
reply politely:

"I couldn't find that information in the resume."

Job Description
----------------
{job_description}

Candidate Resume
----------------
{context}

Question
----------------
{question}

Answer professionally using bullet points whenever appropriate.
"""

        response = self.client.models.generate_content(
            model="gemini-3.5-flash",
            contents=prompt,
        )

        return response.text.strip()