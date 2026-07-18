import streamlit as st
from app import evaluate_resume
from services.chat_service import HiringChatService

# ----------------------------------------------------
# PAGE CONFIG
# ----------------------------------------------------

st.set_page_config(
    page_title="AI Intelligent Hiring System",
    page_icon="🤖",
    layout="wide"
)

# ----------------------------------------------------
# SESSION STATE
# ----------------------------------------------------

if "evaluation_result" not in st.session_state:
    st.session_state.evaluation_result = None

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "chat_service" not in st.session_state:
    st.session_state.chat_service = None

# ----------------------------------------------------
# GEMINI API KEY
# ----------------------------------------------------

st.sidebar.title("⚙️ Settings")

gemini_api_key = ""

# Use Streamlit Secrets if available
try:
    gemini_api_key = st.secrets["GEMINI_API_KEY"]
    st.sidebar.success("✅ Gemini API Key loaded from Secrets.")
except Exception:
    gemini_api_key = st.sidebar.text_input(
        "Gemini API Key",
        type="password",
        help="Paste your Gemini API Key here if not using Streamlit Secrets."
    )

# ----------------------------------------------------
# SIMPLE CSS
# ----------------------------------------------------

st.markdown("""
<style>

.main {
    padding-top: 1rem;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

.metric-card {
    background:#f8f9fa;
    padding:15px;
    border-radius:12px;
    border:1px solid #dddddd;
}

.skill-chip{
    display:inline-block;
    padding:6px 12px;
    margin:4px;
    border-radius:20px;
    background:#E3F2FD;
    color:#1565C0;
    font-size:14px;
}

.missing-chip{
    display:inline-block;
    padding:6px 12px;
    margin:4px;
    border-radius:20px;
    background:#FDECEC;
    color:#C62828;
    font-size:14px;
}

.feedback-box{
    background:#fafafa;
    border-left:5px solid #4CAF50;
    padding:20px;
    border-radius:8px;
}

</style>
""", unsafe_allow_html=True)

# ----------------------------------------------------
# HEADER
# ----------------------------------------------------

st.title("🤖 AI-Powered Intelligent Hiring System")

st.write(
    """
Upload a candidate resume, paste a Job Description,
and evaluate the candidate using:

- Resume Classification
- Semantic Matching
- ATS Scoring
- AI Feedback
"""
)

st.divider()

# ----------------------------------------------------
# INPUTS FORM
# ----------------------------------------------------

with st.form("evaluation_form"):
    uploaded_file = st.file_uploader(
        "Upload Resume (PDF)",
        type=["pdf"]
    )

    job_description = st.text_area(
        "Paste Job Description",
        height=250
    )

    evaluate = st.form_submit_button(
        "🚀 Evaluate Resume",
        use_container_width=True
    )

# ----------------------------------------------------
# EVALUATION TRIGGER
# ----------------------------------------------------

if evaluate:

    if uploaded_file is None:
        st.warning("Please upload a resume.")
        st.stop()

    if not job_description.strip():
        st.warning("Please enter the Job Description.")
        st.stop()

    with st.spinner("Evaluating Resume..."):

        result = evaluate_resume(
            uploaded_file=uploaded_file,
            job_description=job_description,
            gemini_api_key=gemini_api_key,
        )
        # Save evaluation to persistent session state
        st.session_state.evaluation_result = result

        # Create chat service
        st.session_state.chat_service = HiringChatService(
            retriever=result["retriever"],
            api_key=gemini_api_key,
        )

        # Clear previous chat
        st.session_state.chat_history = []

    st.success("Evaluation Completed!")

# ----------------------------------------------------
# DISPLAY RESULTS & INTERACTION BLOCKS
# ----------------------------------------------------

if st.session_state.evaluation_result is not None:
    
    result = st.session_state.evaluation_result

    st.divider()

    # ------------------------------------------------
    # SCORE CARDS
    # ------------------------------------------------

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Resume Category",
        result["predicted_category"]
    )

    col2.metric(
        "ATS Score",
        f'{result["final_score"]:.2f}%'
    )

    col3.metric(
        "Recommendation",
        result["recommendation"]
    )

    st.divider()

    # ------------------------------------------------
    # SCORE BREAKDOWN
    # ------------------------------------------------

    st.subheader("📊 Score Breakdown")

    st.progress(result["final_score"]/100)
    st.write(f"Overall Score : **{result['final_score']:.2f}%**")

    st.progress(result["semantic_score"]/100)
    st.write(f"Semantic Score : **{result['semantic_score']:.2f}%**")

    st.progress(result["skill_score"]/100)
    st.write(f"Skill Match : **{result['skill_score']:.2f}%**")

    st.progress(result["category_confidence"]/100)
    st.write(f"Category Confidence : **{result['category_confidence']:.2f}%**")

    st.divider()
    
    # ------------------------------------------------
    # CANDIDATE SKILLS
    # ------------------------------------------------

    st.subheader("👨‍💼 Candidate Skills")

    if result["candidate_skills"]:

        skills_html = ""

        for skill in result["candidate_skills"]:
            skills_html += (
                f'<span class="skill-chip">{skill}</span>'
            )

        st.markdown(
            skills_html,
            unsafe_allow_html=True
        )

    else:
        st.info("No skills detected from the resume.")

    st.divider()

    # ------------------------------------------------
    # JOB SKILLS
    # ------------------------------------------------

    st.subheader("📋 Job Skills")

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("### 🎯 Required Skills")

        if result["required_skills"]:

            html = ""

            for skill in result["required_skills"]:
                html += (
                    f'<span class="skill-chip">{skill}</span>'
                )

            st.markdown(
                html,
                unsafe_allow_html=True
            )

        else:
            st.info("No required skills found.")

    with col2:

        st.markdown("### ⭐ Preferred Skills")

        if result["preferred_skills"]:

            html = ""

            for skill in result["preferred_skills"]:
                html += (
                    f'<span class="skill-chip">{skill}</span>'
                )

            st.markdown(
                html,
                unsafe_allow_html=True
            )

        else:
            st.info("No preferred skills found.")

    st.divider()

    # ------------------------------------------------
    # MATCHED & MISSING SKILLS
    # ------------------------------------------------

    st.subheader("✅ Skill Analysis")

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("### ✅ Matched Skills")

        if result["matched_skills"]:

            html = ""

            for skill in result["matched_skills"]:
                html += (
                    f'<span class="skill-chip">{skill}</span>'
                )

            st.markdown(
                html,
                unsafe_allow_html=True
            )

        else:
            st.info("No matched skills.")

    with col2:

        st.markdown("### ❌ Missing Skills")

        if result["missing_skills"]:

            html = ""

            for skill in result["missing_skills"]:
                html += (
                    f'<span class="missing-chip">{skill}</span>'
                )

            st.markdown(
                html,
                unsafe_allow_html=True
            )

        else:
            st.success("No missing skills.")

    st.divider()
    
    # ------------------------------------------------
    # AI FEEDBACK
    # ------------------------------------------------

    st.subheader("🤖 AI Feedback")

    st.markdown(
        f"""
        <div class="feedback-box">
        {result["ai_feedback"]}
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.divider()
    
    # ------------------------------------------------
    # AI HIRING ASSISTANT (RAG CHAT)
    # ------------------------------------------------

    st.subheader("💬 AI Hiring Assistant")

    st.write(
        """
        Ask questions about the uploaded candidate.

        Example questions:
        - Summarize this candidate.
        - What are the candidate's strengths?
        - What skills are missing?
        - Is this candidate suitable for this role?
        - Generate interview questions.
        - Recommend improvements for this resume.
        """
    )

    suggestions = [
        "Summarize this candidate.",
        "What are the candidate's strengths?",
        "What skills are missing?",
        "Is this candidate suitable for this job?",
        "Generate 5 interview questions.",
        "How can this resume be improved?"
    ]

    selected_question = st.selectbox(
        "Quick Questions",
        [""] + suggestions
    )

    custom_question = st.text_input(
        "Or ask your own question"
    )

    if custom_question.strip():
        user_question = custom_question

    elif selected_question:
        user_question = selected_question

    else:
        user_question = ""

    ask_button = st.button(
        "💬 Ask AI",
        use_container_width=True
    )

    if ask_button:

        if not user_question:

            st.warning("Please enter a question.")

        else:

            with st.spinner("Thinking..."):

                answer = st.session_state.chat_service.ask(
                    question=user_question,
                    job_description=job_description,
                )

            st.session_state.chat_history.append(
                ("You", user_question)
            )

            st.session_state.chat_history.append(
                ("AI", answer)
            )

    if st.session_state.chat_history:

        st.markdown("### 💬 Conversation")

        for speaker, message in st.session_state.chat_history:

            if speaker == "You":

                st.markdown(
                    f"""
<div style="
background:#E3F2FD;
padding:12px;
border-radius:10px;
margin-bottom:10px;
">
<b>👤 You</b><br>
{message}
</div>
""",
                    unsafe_allow_html=True,
                )

            else:

                st.markdown(
                    f"""
<div style="
background:#F5F5F5;
padding:12px;
border-radius:10px;
border-left:5px solid #4CAF50;
margin-bottom:15px;
">
<b>🤖 AI Hiring Assistant</b><br>
{message}
</div>
""",
                    unsafe_allow_html=True,
                )

    st.divider()

    # ------------------------------------------------
    # DOWNLOAD REPORT
    # ------------------------------------------------

    report = f"""
===============================
AI INTELLIGENT HIRING REPORT
===============================

Resume Category:
{result['predicted_category']}

Recommendation:
{result['recommendation']}

Final ATS Score:
{result['final_score']:.2f}%

Semantic Score:
{result['semantic_score']:.2f}%

Skill Match:
{result['skill_score']:.2f}%

Category Confidence:
{result['category_confidence']:.2f}%

--------------------------------
Candidate Skills
--------------------------------

{', '.join(result['candidate_skills'])}

--------------------------------
Required Skills
--------------------------------

{', '.join(result['required_skills'])}

--------------------------------
Preferred Skills
--------------------------------

{', '.join(result['preferred_skills'])}

--------------------------------
Matched Skills
--------------------------------

{', '.join(result['matched_skills'])}

--------------------------------
Missing Skills
--------------------------------

{', '.join(result['missing_skills'])}

--------------------------------
AI Feedback
--------------------------------

{result['ai_feedback']}
"""

    st.download_button(
        label="📥 Download Evaluation Report",
        data=report,
        file_name="candidate_evaluation_report.txt",
        mime="text/plain",
        use_container_width=True,
    )

    st.divider()

# ------------------------------------------------
# FOOTER
# ------------------------------------------------

st.markdown(
    """
    <center>

    <h4>🤖 AI-Powered Intelligent Hiring System</h4>

    Resume Classification • Semantic Matching • ATS Scoring • Gemini AI

    </center>
    """,
    unsafe_allow_html=True,
)