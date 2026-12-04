
import streamlit as st
from groq import Groq

st.set_page_config(page_title="AFXX AI Interview Assistant", page_icon="👾", layout="wide")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@500;700;900&family=Rajdhani:wght@500;600;700&display=swap');

.stApp {
    background: radial-gradient(circle at top, #063b2c, #020807 55%, #000);
    color: #d4ffe9;
    font-family: 'Rajdhani', sans-serif;
}

h1, h2, h3 {
    color: #00ff9d !important;
    font-family: 'Orbitron', sans-serif !important;
    text-shadow: 0 0 12px #00ff9d;
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #031c14, #000);
    border-right: 1px solid #00ff9d;
}

.stButton > button {
    background: linear-gradient(90deg, #00ff9d, #00bfff);
    color: #00150c !important;
    font-weight: 900;
    border: none;
    border-radius: 12px;
    transition: 0.3s;
    width: 100%;
}

.stButton > button:hover {
    transform: scale(1.04);
    box-shadow: 0 0 25px #00ff9d;
}

.stSelectbox div[data-baseweb="select"] {
    border: 1px solid #00ff9d;
    border-radius: 10px;
    transition: 0.3s;
}

.stSelectbox div[data-baseweb="select"]:hover {
    transform: scale(1.03);
    box-shadow: 0 0 18px #00ff9d;
}

[data-testid="stExpander"] {
    border: 1px solid #00ff9d66;
    border-radius: 12px;
    background: #03150e;
}

.welcome {
    text-align: center;
    font-family: 'Orbitron', sans-serif;
    font-size: clamp(24px, 4vw, 48px);
    font-weight: 900;
    color: #00ff9d;
    text-shadow: 0 0 15px #00ff9d, 0 0 35px #00ff9d;
    animation: zoom 2s ease;
}

@keyframes zoom {
    0% {opacity: 0; transform: scale(0.2); letter-spacing: 15px;}
    60% {opacity: 1; transform: scale(1.15);}
    100% {opacity: 1; transform: scale(1); letter-spacing: 2px;}
}

.subtitle {
    text-align: center;
    color: #00ff9d;
    letter-spacing: 5px;
    font-size: 17px;
}

[data-testid="stMarkdownContainer"] p {
    color: #c4ffe3;
}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="welcome">
WELCOME TO<br>AFXX TECHNICAL WORLD
</div>
<div class="subtitle">
SYSTEM INITIALIZED • ACCESS GRANTED
</div>
""", unsafe_allow_html=True)

st.markdown("---")

with st.sidebar:
    st.markdown("<h1 style='text-align:center'>👾 AFXX</h1>", unsafe_allow_html=True)
    st.markdown("<p style='text-align:center;color:#00ff9d'>TECHNICAL PROFILE</p>", unsafe_allow_html=True)

    with st.expander("👤 MY PROFILE", expanded=True):
        name = st.text_input("Name", "Mohamed Afzhal Wahab")
        year = st.text_input("Year", "3rd Year B.Tech")
        college = st.text_input("College", "Sethu Institute of Technology")
        intro = st.text_area(
            "Self Introduction",
            "I am an Artificial Intelligence and Data Science student passionate about AI, Machine Learning and Full Stack Development."
        )

    with st.expander("💻 PROJECT DESCRIPTION"):
        project = st.text_area(
            "Project",
            "AFXX AI Interview Assistant is an AI-powered interview preparation platform that generates personalized questions based on job role and difficulty."
        )

    st.markdown("---")
    st.markdown("<h3 style='text-align:center'>🟢 SYSTEM ONLINE</h3>", unsafe_allow_html=True)
    st.caption("Powered by Groq AI")

st.markdown("<h2 style='text-align:center'>⚡ AFXX AI INTERVIEW ASSISTANT ⚡</h2>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center'>Created by Afzhal</p>", unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    role = st.selectbox(
        "🎯 SELECT JOB ROLE",
        ["Python Developer", "Java Developer", "Data Analyst", "Full Stack Developer"]
    )

with col2:
    difficulty = st.selectbox(
        "📊 SELECT DIFFICULTY",
        ["Beginner", "Intermediate", "Advanced"]
    )

st.markdown("---")

model_choice = st.radio(
    "🤖 SELECT AI MODEL",
    ["OpenAI GPT-OSS 120B", "OpenAI GPT-OSS 20B", "Qwen 3 32B"],
    horizontal=True
)

model_mapping = {
    "OpenAI GPT-OSS 120B": "openai/gpt-oss-120b",
    "OpenAI GPT-OSS 20B": "openai/gpt-oss-20b",
    "Qwen 3 32B": "qwen/qwen3-32b"
}

selected_model = model_mapping[model_choice]

st.markdown("---")

if st.button("🚀 GENERATE INTERVIEW QUESTIONS"):
    try:
        key = st.secrets["GROQ_API_KEY"]
        client = Groq(api_key=key)

        prompt = f"""
Generate exactly 5 professional interview questions.

Job Role: {role}
Difficulty: {difficulty}

Beginner: Basic concepts and fundamentals.
Intermediate: Practical knowledge, coding and problem-solving.
Advanced: Complex technical concepts, architecture and optimization.

Include technical and scenario-based questions.
Number all questions clearly.
Do not provide answers.
"""

        with st.spinner("⚡ AFXX AI IS GENERATING YOUR QUESTIONS..."):
            response = client.chat.completions.create(
                model=selected_model,
                messages=[
                    {
                        "role": "system",
                        "content": "You are an expert technical interviewer with 10 years of experience."
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                temperature=0.7
            )

            output = response.choices[0].message.content

        st.success("INTERVIEW QUESTIONS GENERATED SUCCESSFULLY!")
        st.subheader("🧠 YOUR INTERVIEW QUESTIONS")
        st.markdown(output)

        st.markdown("---")
        st.write("Job Role:", role)
        st.write("Difficulty:", difficulty)
        st.write("AI Model:", model_choice)

    except KeyError:
        st.error("GROQ_API_KEY is missing in Streamlit Secrets.")

    except Exception as e:
        st.error(f"ERROR: {e}")

st.markdown("---")
st.markdown("""
<div style="text-align:center;color:#00ff9d;font-family:Orbitron">
⚡ AFXX TECHNICAL WORLD ⚡<br>
BUILD • INNOVATE • DOMINATE
</div>
""", unsafe_allow_html=True)
