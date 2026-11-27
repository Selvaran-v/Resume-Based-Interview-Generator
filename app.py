
import streamlit as st
import random
from pypdf import PdfReader

st.set_page_config(
    page_title="AI Interview Question Generator",
    page_icon="🎯",
    layout="wide"
)

# ---------- DESIGN ----------
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #101827, #1e293b);
    color: white;
}
h1, h2, h3, p, label {
    color: white !important;
}
.stButton > button {
    background: #7c3aed;
    color: white;
    border-radius: 10px;
    border: none;
    padding: 10px 20px;
    font-weight: bold;
}
.stButton > button:hover {
    background: #6d28d9;
    color: white;
}
</style>
""", unsafe_allow_html=True)

# ---------- QUESTION DATABASE ----------
skill_questions = {
    "Python": [
        "What are the main features of Python?",
        "Explain lists and tuples in Python.",
        "What is the difference between a list and a dictionary?",
        "Explain OOP concepts in Python.",
        "What are Python decorators?",
        "What is exception handling?"
    ],
    "SQL": [
        "What is SQL?",
        "Explain primary key and foreign key.",
        "What is the difference between DELETE and TRUNCATE?",
        "Explain different types of joins.",
        "What is normalization?",
        "What is the difference between WHERE and HAVING?"
    ],
    "Machine Learning": [
        "What is Machine Learning?",
        "Explain supervised and unsupervised learning.",
        "What is overfitting?",
        "Explain the bias-variance tradeoff.",
        "What is a confusion matrix?",
        "What is the difference between classification and regression?"
    ],
    "NLP": [
        "What is Natural Language Processing?",
        "Explain tokenization.",
        "What is stemming and lemmatization?",
        "What are stop words?",
        "What is TF-IDF?",
        "What are word embeddings?"
    ],
    "Java": [
        "What are the main features of Java?",
        "Explain inheritance in Java.",
        "What is polymorphism?",
        "What is the difference between JDK, JRE and JVM?",
        "What is an interface?",
        "Explain exception handling in Java."
    ],
    "HTML": [
        "What is HTML?",
        "What are semantic HTML elements?",
        "Explain the difference between div and span.",
        "What are HTML forms?",
        "What is the purpose of the alt attribute?"
    ],
    "CSS": [
        "What is CSS?",
        "Explain the CSS box model.",
        "What is Flexbox?",
        "What is the difference between class and ID selectors?",
        "What is responsive web design?"
    ],
    "Flask": [
        "What is Flask?",
        "What are routes in Flask?",
        "What is a Flask application?",
        "How do you handle form data in Flask?",
        "What is the purpose of templates in Flask?"
    ],
    "Pandas": [
        "What is Pandas in Python?",
        "What is a DataFrame?",
        "How do you handle missing values?",
        "What is the difference between loc and iloc?",
        "How do you read a CSV file using Pandas?"
    ],
    "NumPy": [
        "What is NumPy?",
        "What is a NumPy array?",
        "How is NumPy different from Python lists?",
        "What is broadcasting?",
        "How do you perform matrix operations using NumPy?"
    ],
    "Deep Learning": [
        "What is Deep Learning?",
        "What is an artificial neural network?",
        "What is an activation function?",
        "Explain forward propagation and backpropagation.",
        "What is a convolutional neural network?"
    ],
    "Computer Vision": [
        "What is Computer Vision?",
        "What is image classification?",
        "What is object detection?",
        "What is OpenCV?",
        "What is image segmentation?"
    ],
    "Git": [
        "What is Git?",
        "What is the difference between Git and GitHub?",
        "What is a Git commit?",
        "Explain git push and git pull.",
        "What is a branch in Git?"
    ],
    "APIs": [
        "What is an API?",
        "What is a REST API?",
        "Explain GET and POST requests.",
        "What is JSON?",
        "What are HTTP status codes?"
    ]
}

hr_questions = [
    "Tell me about yourself.",
    "What are your strengths and weaknesses?",
    "Why should we hire you?",
    "Why do you want to join our company?",
    "Where do you see yourself in five years?",
    "Describe a challenging situation you handled.",
    "Are you comfortable working in a team?",
    "How do you handle pressure?",
    "What motivates you?",
    "Do you have any questions for us?"
]

scenario_questions = [
    "You are given a project with a tight deadline. How will you complete it?",
    "Your code produces an unexpected error. How will you debug it?",
    "A team member disagrees with your solution. How will you handle it?",
    "You have to learn a new technology quickly. What will you do?",
    "Your application suddenly stops working. How will you investigate?",
    "You receive incomplete project requirements. What steps will you take?",
    "Your model gives poor prediction accuracy. How will you improve it?",
    "You discover a bug just before a project demonstration. What will you do?"
]

role_questions = {
    "Machine Learning Engineer": [
        "How do you select a suitable ML algorithm?",
        "How do you evaluate a machine learning model?",
        "Explain the complete ML pipeline."
    ],
    "Data Engineer": [
        "What is ETL?",
        "What is the difference between batch and stream processing?",
        "How do you handle missing data in a pipeline?"
    ],
    "Python Developer": [
        "Explain Python memory management.",
        "What are generators in Python?",
        "How do you manage Python dependencies?"
    ],
    "Software Developer": [
        "Explain the software development life cycle.",
        "What is the difference between testing and debugging?",
        "What is version control?"
    ],
    "AI Engineer": [
        "What is the difference between AI and ML?",
        "What is a neural network?",
        "How do you evaluate an AI system?"
    ]
}

# ---------- SKILL DETECTION ----------
skill_keywords = {
    "Python": ["python"],
    "SQL": ["sql", "mysql", "postgresql", "database"],
    "Machine Learning": ["machine learning", "scikit-learn", "sklearn"],
    "NLP": ["nlp", "natural language processing", "text processing"],
    "Java": ["java"],
    "HTML": ["html"],
    "CSS": ["css"],
    "Flask": ["flask"],
    "Pandas": ["pandas"],
    "NumPy": ["numpy"],
    "Deep Learning": ["deep learning", "tensorflow", "pytorch"],
    "Computer Vision": ["computer vision", "opencv"],
    "Git": ["git", "github"],
    "APIs": ["api", "rest api"]
}

def detect_skills(resume_text):
    text = resume_text.lower()
    detected = []

    for skill, keywords in skill_keywords.items():
        if any(keyword in text for keyword in keywords):
            detected.append(skill)

    return detected

# ---------- MAIN APPLICATION ----------
st.title("🎯 AI Interview Question Generator")
st.write("Generate interview practice questions based on your resume and target job role.")

st.divider()

col1, col2 = st.columns(2)

with col1:
    st.subheader("📄 Upload Resume")
    uploaded_file = st.file_uploader(
        "Upload your resume PDF",
        type=["pdf"]
    )

with col2:
    st.subheader("💼 Target Job Role")
    job_role = st.selectbox(
        "Select your target role",
        [
            "Machine Learning Engineer",
            "Data Engineer",
            "Python Developer",
            "Software Developer",
            "AI Engineer",
            "Other"
        ]
    )

resume_text = ""

if uploaded_file:
    try:
        reader = PdfReader(uploaded_file)
        resume_text = "\n".join(
            page.extract_text() or "" for page in reader.pages
        )
        if resume_text.strip():
            st.success("Resume uploaded and text extracted successfully!")
        else:
            st.warning("No readable text found. This may be a scanned PDF.")
    except Exception:
        st.error("Unable to read this PDF. Please upload another PDF.")

st.subheader("✍️ Or Paste Resume Details")
pasted_text = st.text_area(
    "Paste your skills, education and project details here",
    height=150,
    placeholder="Example: Python, SQL, Machine Learning, NLP..."
)

if pasted_text.strip():
    resume_text = pasted_text

detected_skills = detect_skills(resume_text)

if detected_skills:
    st.subheader("🔍 Detected Skills")
    st.write(", ".join(detected_skills))
elif resume_text.strip():
    st.info("No matching skills detected. Try adding your technical skills.")

# ---------- GENERATE QUESTIONS ----------
if "question_set" not in st.session_state:
    st.session_state.question_set = None

def generate_questions():
    technical = []

    for skill in detected_skills:
        technical.extend(skill_questions.get(skill, []))

    random.shuffle(technical)

    if not technical:
        technical = [
            "Explain the main technical skills mentioned in your resume.",
            "Describe one technical project you have completed.",
            "How do you solve a technical problem?"
        ]

    role_specific = role_questions.get(job_role, [])

    return {
        "Technical Questions": technical[:10],
        "Role-Based Questions": role_specific,
        "HR Questions": random.sample(
            hr_questions, min(5, len(hr_questions))
        ),
        "Scenario-Based Questions": random.sample(
            scenario_questions, min(5, len(scenario_questions))
        )
    }

if st.button("🚀 Generate Interview Questions", use_container_width=True):
    if not resume_text.strip():
        st.warning("Please upload a resume or paste your resume details first.")
    else:
        st.session_state.question_set = generate_questions()

if st.button("🔄 Generate Another Set", use_container_width=True):
    if resume_text.strip():
        st.session_state.question_set = generate_questions()
    else:
        st.warning("Please provide your resume details first.")

# ---------- DISPLAY QUESTIONS ----------
if st.session_state.question_set:
    st.divider()
    st.header("📚 Your Interview Preparation Questions")

    all_questions = []

    for category, questions in st.session_state.question_set.items():
        st.subheader(category)

        if questions:
            for index, question in enumerate(questions, 1):
                st.write(f"**{index}.** {question}")
                all_questions.append(f"{category}\n{index}. {question}")
        else:
            st.write("No questions available for this category.")

    download_text = "\n\n".join(all_questions)

    st.download_button(
        label="📥 Download Interview Questions",
        data=download_text,
        file_name="interview_questions.txt",
        mime="text/plain",
        use_container_width=True
    )

st.divider()
st.caption("Interview Question Generator | Practice and prepare with confidence")
