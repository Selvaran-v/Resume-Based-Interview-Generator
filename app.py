
import streamlit as st
import random

# PAGE CONFIGURATION
st.set_page_config(
    page_title="AI Interview Generator",
    page_icon="🎯",
    layout="wide"
)

# CUSTOM DESIGN
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #eef2ff, #f5eaff, #e0f2fe);
}

.block-container {
    max-width: 1100px;
    padding-top: 2rem;
}

.hero {
    background: linear-gradient(120deg, #4f46e5, #9333ea, #2563eb);
    padding: 40px;
    border-radius: 22px;
    color: white;
    text-align: center;
    margin-bottom: 30px;
    box-shadow: 0 10px 30px rgba(79,70,229,0.25);
}

.hero h1 {
    color: white;
    font-size: 38px;
}

.hero p {
    color: #f1f5f9;
    font-size: 17px;
}

div[data-testid="stTextArea"] textarea,
div[data-testid="stTextInput"] input {
    background-color: white;
    border: 2px solid #c4b5fd;
    border-radius: 12px;
}

.stButton > button {
    background: linear-gradient(90deg, #4f46e5, #9333ea);
    color: white;
    border: none;
    border-radius: 12px;
    padding: 12px;
    font-weight: bold;
    width: 100%;
}

.question-card {
    background: white;
    padding: 18px 22px;
    border-left: 6px solid #8b5cf6;
    border-radius: 13px;
    margin: 13px 0;
    box-shadow: 0 4px 14px rgba(79,70,229,0.09);
    color: #312e81;
    font-size: 16px;
}

.footer {
    text-align: center;
    color: #64748b;
    padding: 25px;
}
</style>
""", unsafe_allow_html=True)

# HEADER
st.markdown("""
<div class="hero">
    <h1>🎯 AI Interview Question Generator</h1>
    <p>Your Personal Interview Preparation Assistant</p>
    <p>✨ Prepare Smarter • Practice Better • Achieve More</p>
</div>
""", unsafe_allow_html=True)

# INPUT SECTION
st.subheader("📝 Enter Your Details")

resume = st.text_area(
    "📄 Paste Your Resume Details",
    placeholder="Enter your education, skills, projects and experience...",
    height=180
)

job_role = st.text_input(
    "💼 Target Job Role",
    placeholder="Example: Machine Learning Engineer"
)

# QUESTION GENERATION
if st.button("✨ Generate Interview Questions"):

    if resume.strip() and job_role.strip():

        skills = [
            "Python", "SQL", "Machine Learning",
            "Deep Learning", "NLP", "Java",
            "HTML", "CSS", "Flask", "FastAPI",
            "Data Structures", "Algorithms",
            "Pandas", "NumPy", "TensorFlow",
            "Scikit-learn", "Git", "API",
            "Data Analysis", "Statistics",
            "Computer Vision", "Artificial Intelligence"
        ]

        detected_skills = [
            skill for skill in skills
            if skill.lower() in resume.lower()
        ]

        if not detected_skills:
            detected_skills = ["technical skills"]

        templates = [
            "Explain your experience with {}.",
            "What are the important concepts of {}?",
            "How have you used {} in your projects?",
            "What challenges have you faced while working with {}?",
            "Compare {} with related technologies.",
            "Explain a real-world application of {}.",
            "How would you improve your knowledge of {}?",
            "What are the advantages and limitations of {}?",
            "Describe a problem you solved using {}.",
            "How would you explain {} to a beginner?",
            "How would you troubleshoot an issue involving {}?",
            "What are the best practices when using {}?",
            "Describe the architecture of a project using {}.",
            "How would you optimize performance using {}?",
            "What happens if {} is used incorrectly?"
        ]

        question_bank = []

        # SKILL-BASED QUESTIONS
        for skill in detected_skills:
            for template in templates:
                question_bank.append(template.format(skill))

        # HR AND JOB ROLE QUESTIONS
        hr_questions = [
            "Tell me about yourself.",
            "What are your strengths and weaknesses?",
            "Why should we hire you?",
            "Where do you see yourself in five years?",
            "How do you handle pressure?",
            "Describe your teamwork experience.",
            "Explain your most challenging project.",
            "What motivates you?",
            "How do you manage your time?",
            "Describe a mistake and what you learned from it.",
            "Why are you interested in this company?",
            "How do you handle feedback?",
            "What are your career goals?",
            "How do you learn new technologies?",
            "Describe a situation where you solved a problem."
        ]

        for question in hr_questions:
            question_bank.append(question)

        role_questions = [
            f"Why did you choose the {job_role} role?",
            f"What skills are important for a {job_role}?",
            f"What responsibilities do you expect as a {job_role}?",
            f"How would you solve a real-world problem as a {job_role}?",
            f"What tools would you use as a {job_role}?",
            f"How would you contribute to a team as a {job_role}?",
            f"What challenges might you face as a {job_role}?",
            f"How would you improve your performance as a {job_role}?"
        ]

        question_bank.extend(role_questions)

        # SCENARIO-BASED VARIATIONS
        scenario_templates = [
            "How would you use {} to solve a real-world problem?",
            "A project is failing because of {}. How would you fix it?",
            "How would you explain {} during a client meeting?",
            "How would you improve an existing system using {}?",
            "Your team faces an issue with {}. What would you do?",
            "How would you test a solution involving {}?",
            "How would you design a project using {}?",
            "What would you do if {} produced unexpected results?",
            "How would you compare two approaches involving {}?",
            "How would you apply {} in a large-scale application?"
        ]

        for i in range(1000):
            skill = random.choice(detected_skills)
            template = random.choice(scenario_templates)

            question_bank.append(
                f"Scenario {i + 1}: " + template.format(skill)
            )

        # REMOVE DUPLICATES
        unique_questions = list(dict.fromkeys(question_bank))

        # QUESTION BANK DETAILS
        st.markdown("## 🌟 Interview Question Bank")

        col1, col2, col3 = st.columns(3)

        col1.metric("Total Questions", f"{len(unique_questions):,}")
        col2.metric("Detected Skills", len(detected_skills))
        col3.metric("Job Role", job_role)

        st.info(
            "This question bank contains skill-based, HR, "
            "job-role and scenario-based questions."
        )

        # SELECT QUESTION COUNT
        number = st.slider(
            "Select how many questions you want",
            min_value=5,
            max_value=min(100, len(unique_questions)),
            value=10
        )

        # GENERATE RANDOM QUESTIONS
        if st.button("🔄 Generate Another Set"):
            pass

        selected_questions = random.sample(
            unique_questions,
            number
        )

        st.markdown("## 💡 Your Interview Questions")

        for i, question in enumerate(selected_questions, 1):

            st.markdown(
                f'<div class="question-card">'
                f'💡 <b>Question {i}</b><br><br>'
                f'{question}</div>',
                unsafe_allow_html=True
            )

        # DOWNLOAD QUESTIONS
        question_text = "\n".join(
            f"{i}. {q}"
            for i, q in enumerate(selected_questions, 1)
        )

        st.download_button(
            label="📥 Download Interview Questions",
            data=question_text,
            file_name="interview_questions.txt",
            mime="text/plain"
        )

    else:
        st.warning(
            "⚠️ Please enter your resume details and job role."
        )

# FOOTER
st.markdown("""
<div class="footer">
    💜 AI Interview Question Generator |
    Built with Python & Streamlit
</div>
""", unsafe_allow_html=True)
