
import streamlit as st
from groq import Groq

st.set_page_config(
    page_title="AFXX AI Interview Assistant",
    page_icon="👾",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@500;600;700;800&family=Rajdhani:wght@500;600;700&display=swap');

.stApp {
    background: radial-gradient(ellipse at top, #10251e 0%, #080e0c 48%, #050706 100%);
    color: #d5e5dc;
    font-family: 'Rajdhani', sans-serif;
}

[data-testid="stHeader"] {
    background: transparent;
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0b1912, #060b08);
    border-right: 1px solid #315b43;
}

h1, h2, h3 {
    color: #45d99b !important;
    font-family: 'Orbitron', sans-serif !important;
    text-shadow: 0 0 6px #36d69a44;
}

p, label {
    color: #d5e5dc;
}

.welcome {
    text-align: center;
    font-family: 'Orbitron', sans-serif;
    font-size: clamp(25px, 4vw, 46px);
    font-weight: 800;
    color: #42d99a;
    animation: welcomeZoom 2s ease-in-out;
    padding: 35px 5px 15px;
}

@keyframes welcomeZoom {
    0% {
        opacity: 0;
        transform: scale(0.45);
        letter-spacing: 12px;
    }
    60% {
        opacity: 1;
        transform: scale(1.12);
    }
    100% {
        opacity: 1;
        transform: scale(1);
        letter-spacing: 2px;
    }
}

.subtitle {
    text-align: center;
    color: #91c9ac;
    letter-spacing: 4px;
    font-size: 16px;
}

.stSelectbox {
    position: relative;
    z-index: 2;
    transition: transform 0.35s ease, filter 0.35s ease;
}

.stSelectbox:hover {
    transform: perspective(700px) translateZ(40px) scale(1.055);
    filter: brightness(1.15);
    z-index: 10;
}

.stSelectbox div[data-baseweb="select"] {
    border: 1px solid #397d5b;
    border-radius: 10px;
    transition: all 0.35s ease;
}

.stSelectbox:hover div[data-baseweb="select"] {
    border-color: #42d99b;
    box-shadow: 0 5px 18px #36d69a33;
}

.stButton > button {
    background: linear-gradient(100deg, #164b35, #20704d);
    color: #e4fff0 !important;
    border: 1px solid #459b70;
    border-radius: 10px;
    font-family: 'Orbitron', sans-serif;
    font-weight: 700;
    width: 100%;
    transition: all 0.3s ease;
}

.stButton > button:hover {
    background: #25865b;
    transform: scale(1.025);
    box-shadow: 0 4px 18px #36d69a44;
}

[data-testid="stExpander"] {
    background: #101b15;
    border: 1px solid #315d46;
    border-radius: 12px;
}

[data-testid="stRadio"] label {
    color: #a9e9c6 !important;
}

[data-testid="stTextInput"] input,
[data-testid="stTextArea"] textarea {
    border: 1px solid #315d46;
    border-radius: 9px;
}

hr {
    border-color: #315d46;
}

[data-testid="stSpinner"] {
    color: #42d99a;
}

.footer {
    text-align: center;
    color: #74bd98;
    font-family: 'Orbitron', sans-serif;
    letter-spacing: 2px;
    line-height: 2;
}
</style>
""", unsafe_allow_html=True)

st.html("""
<script>
(() => {
    if (window.parent.document.getElementById("afxx-star-style")) return;

    const doc = window.parent.document;

    const style = doc.createElement("style");
    style.id = "afxx-star-style";
    style.textContent = `
        .afxx-cursor-star {
            position: fixed;
            pointer-events: none;
            z-index: 999999;
            color: #55dfa2;
            text-shadow: 0 0 8px #55dfa2;
            font-size: 15px;
            transition: opacity .65s ease, transform .65s ease;
        }
    `;
    doc.head.appendChild(style);

    doc.addEventListener("mousemove", function(e) {
        if (Math.random() > 0.35) return;

        const star = doc.createElement("span");
        star.className = "afxx-cursor-star";
        star.textContent = ["✦", "✧", "⋆"][Math.floor(Math.random() * 3)];

        star.style.left = e.clientX + "px";
        star.style.top = e.clientY + "px";

        doc.body.appendChild(star);

        requestAnimationFrame(() => {
            star.style.opacity = "0";
            star.style.transform = "translateY(-22px) scale(0.3)";
        });

        setTimeout(() => star.remove(), 700);
    });
})();
</script>
""", unsafe_allow_javascript=True)

st.markdown("""
<div class="welcome">
WELCOME TO<br>
AFXX TECHNICAL WORLD
</div>
<div class="subtitle">
SYSTEM INITIALIZED • ACCESS GRANTED
</div>
""", unsafe_allow_html=True)

st.markdown("---")

with st.sidebar:
    st.markdown(
        "<h1 style='text-align:center'>👾 AFXX</h1>",
        unsafe_allow_html=True
    )

    st.markdown(
        "<p style='text-align:center;color:#45d99b'>TECHNICAL PROFILE</p>",
        unsafe_allow_html=True
    )

    st.markdown("---")

    with st.expander("👤 MY PROFILE", expanded=True):
        name = st.text_input("Name", "Mohamed Afzhal Wahab")
        year = st.text_input("Year", "3rd Year B.Tech")
        college = st.text_input("College", "Sethu Institute of Technology")
        intro = st.text_area(
            "Self Introduction",
            "I am an Artificial Intelligence and Data Science student passionate about AI, Machine Learning and Full Stack Development."
        )

    with st.expander("💻 PROJECT DESCRIPTION", expanded=False):
        project = st.text_area(
            "Project Description",
            "AFXX AI Interview Assistant is an AI-powered interview preparation platform that generates personalized interview questions based on job role and difficulty level."
        )

    st.markdown("---")

    st.markdown(
        "<h3 style='text-align:center'>🟢 SYSTEM ONLINE</h3>",
        unsafe_allow_html=True
    )

    st.caption("POWERED BY GROQ AI")

st.markdown("""
<h2 style="text-align:center">
⚡ AFXX AI INTERVIEW ASSISTANT ⚡
</h2>
""", unsafe_allow_html=True)

st.markdown(
    "<p style='text-align:center'>Created by Afzhal</p>",
    unsafe_allow_html=True
)

col1, col2 = st.columns(2)

with col1:
    role = st.selectbox(
        "🎯 SELECT JOB ROLE",
        [
            "Python Developer",
            "Java Developer",
            "Data Analyst",
            "Full Stack Developer"
        ]
    )

with col2:
    difficulty = st.selectbox(
        "📊 SELECT DIFFICULTY",
        [
            "Beginner",
            "Intermediate",
            "Advanced"
        ]
    )

st.markdown("---")

model_choice = st.radio(
    "🤖 SELECT AI MODEL",
    [
        "OpenAI GPT-OSS 120B",
        "OpenAI GPT-OSS 20B",
        "Qwen 3 32B"
    ],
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
You are interviewing a candidate.

Candidate Name: {name}
Education: {year}
College: {college}
Self Introduction: {intro}
Project Description: {project}

Job Role: {role}
Difficulty Level: {difficulty}

Generate exactly 5 professional interview questions.

Difficulty instructions:

Beginner:
Ask fundamental concepts and basic technical questions.

Intermediate:
Ask practical questions, coding questions and problem-solving questions.

Advanced:
Ask complex technical questions, system design, architecture and optimization questions.

Include technical and scenario-based questions.
Number every question clearly.
Do not provide answers.
Keep the questions relevant to the selected job role and difficulty.
"""

        with st.spinner("AFXX AI IS GENERATING YOUR QUESTIONS..."):
            response = client.chat.completions.create(
                model=selected_model,
                messages=[
                    {
                        "role": "system",
                        "content": "You are a professional technical interviewer with 10 years of experience."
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

        st.write("Candidate:", name)
        st.write("Job Role:", role)
        st.write("Difficulty:", difficulty)
        st.write("Selected Model:", model_choice)

    except KeyError:
        st.error("GROQ_API_KEY is missing. Please check Streamlit Secrets.")

    except Exception as e:
        st.error(f"AI ERROR: {e}")

st.markdown("---")

st.markdown("""
<div class="footer">
⚡ AFXX TECHNICAL WORLD ⚡<br>
BUILD • INNOVATE • DOMINATE
</div>
""", unsafe_allow_html=True)
