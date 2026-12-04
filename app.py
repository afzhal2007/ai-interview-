
import streamlit as st
from groq import Groq

st.set_page_config(
    page_title="AFXX AI Interview Assistant",
    page_icon="♛",
    layout="wide",
    initial_sidebar_state="expanded"
)

if "afxx_intro_played" not in st.session_state:
    st.session_state.afxx_intro_played = False

if not st.session_state.afxx_intro_played:
    st.html("""
    <style>
    #afxx-intro {
        position: fixed;
        inset: 0;
        z-index: 999999;
        background: #030806;
        display: flex;
        align-items: center;
        justify-content: center;
        perspective: 1400px;
        overflow: hidden;
        animation: sceneOut 0.8s ease 5s forwards;
    }

    .afxx-door {
        position: absolute;
        top: 0;
        height: 100%;
        width: 50%;
        background: linear-gradient(110deg,#101b16,#263b30,#080e0b);
        border: 2px solid #426b52;
        box-shadow: inset 0 0 35px #000;
        z-index: 3;
    }

    .afxx-left {
        left: 0;
        transform-origin: left center;
        animation: openLeft 4s cubic-bezier(.7,0,.2,1) 0.8s forwards;
    }

    .afxx-right {
        right: 0;
        transform-origin: right center;
        animation: openRight 4s cubic-bezier(.7,0,.2,1) 0.8s forwards;
    }

    .afxx-door::after {
        content: "";
        position: absolute;
        top: 50%;
        right: 25px;
        width: 9px;
        height: 65px;
        border-radius: 8px;
        background: #62b98b;
        box-shadow: 0 0 12px #62b98b;
    }

    .afxx-right::after {
        left: 25px;
    }

    .afxx-welcome {
        position: relative;
        z-index: 2;
        text-align: center;
        color: #55d99b;
        font-family: Arial, sans-serif;
        font-size: clamp(24px,5vw,55px);
        font-weight: 900;
        letter-spacing: 4px;
        text-shadow: 0 0 15px #36d69a;
        opacity: 0;
        animation: reveal 1s ease 2.8s forwards;
    }

    .afxx-welcome small {
        display: block;
        font-size: 14px;
        letter-spacing: 6px;
        margin-top: 20px;
    }

    @keyframes openLeft {
        to { transform: rotateY(-105deg); }
    }

    @keyframes openRight {
        to { transform: rotateY(105deg); }
    }

    @keyframes reveal {
        from {
            opacity: 0;
            transform: scale(.7);
        }
        to {
            opacity: 1;
            transform: scale(1);
        }
    }

    @keyframes sceneOut {
        to {
            opacity: 0;
            visibility: hidden;
            pointer-events: none;
        }
    }

    .afxx-star {
        position: fixed;
        z-index: 999998;
        pointer-events: none;
        color: #62dba0;
        font-size: 15px;
        text-shadow: 0 0 8px #62dba0;
        transition: opacity .7s ease, transform .7s ease;
    }
    </style>

    <div id="afxx-intro">
        <div class="afxx-welcome">
            WELCOME TO<br>
            AFXX TECHNICAL WORLD
            <small>ACCESS GRANTED • SYSTEM ONLINE</small>
        </div>
        <div class="afxx-door afxx-left"></div>
        <div class="afxx-door afxx-right"></div>
    </div>

    <script>
    (() => {
        const doc = window.parent.document;

        if (doc.getElementById("afxx-star-listener")) return;

        const marker = doc.createElement("div");
        marker.id = "afxx-star-listener";
        marker.style.display = "none";
        doc.body.appendChild(marker);

        doc.addEventListener("mousemove", function(e) {
            if (Math.random() > 0.3) return;

            const star = doc.createElement("span");
            star.className = "afxx-star";
            star.textContent = ["✦", "✧", "⋆"][Math.floor(Math.random() * 3)];

            star.style.left = e.clientX + "px";
            star.style.top = e.clientY + "px";

            doc.body.appendChild(star);

            requestAnimationFrame(() => {
                star.style.opacity = "0";
                star.style.transform = "translateY(-22px) scale(.3)";
            });

            setTimeout(() => star.remove(), 750);
        });

        setTimeout(() => {
            doc.getElementById("afxx-intro")?.remove();
        }, 5900);
    })();
    </script>
    """, unsafe_allow_javascript=True)

    st.session_state.afxx_intro_played = True

else:
    st.html("""
    <script>
    (() => {
        const doc = window.parent.document;

        if (doc.getElementById("afxx-star-listener")) return;

        const marker = doc.createElement("div");
        marker.id = "afxx-star-listener";
        marker.style.display = "none";
        doc.body.appendChild(marker);

        doc.addEventListener("mousemove", function(e) {
            if (Math.random() > 0.3) return;

            const star = doc.createElement("span");
            star.textContent = "✦";
            star.style.cssText =
                "position:fixed;z-index:999998;pointer-events:none;color:#62dba0;" +
                "font-size:15px;text-shadow:0 0 8px #62dba0;transition:all .7s ease;" +
                "left:" + e.clientX + "px;top:" + e.clientY + "px";

            doc.body.appendChild(star);

            requestAnimationFrame(() => {
                star.style.opacity = "0";
                star.style.transform = "translateY(-22px) scale(.3)";
            });

            setTimeout(() => star.remove(), 750);
        });
    })();
    </script>
    """, unsafe_allow_javascript=True)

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

.stSelectbox {
    position: relative;
    z-index: 2;
    transition: transform .35s ease, filter .35s ease;
}

.stSelectbox:hover {
    transform: perspective(700px) translateZ(35px) scale(1.045);
    filter: brightness(1.12);
    z-index: 10;
}

.stSelectbox div[data-baseweb="select"] {
    border: 1px solid #397d5b;
    border-radius: 10px;
    transition: all .35s ease;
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
    transition: all .3s ease;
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

.footer {
    text-align: center;
    color: #74bd98;
    font-family: 'Orbitron', sans-serif;
    letter-spacing: 2px;
    line-height: 2;
}
</style>
""", unsafe_allow_html=True)

with st.sidebar:
    st.markdown("<h1 style='text-align:center'> ♛ AFXX</h1>", unsafe_allow_html=True)
    st.markdown("<p style='text-align:center;color:#45d99b'>TECHNICAL PROFILE</p>", unsafe_allow_html=True)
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
    st.markdown("<h3 style='text-align:center'>🟢 SYSTEM ONLINE</h3>", unsafe_allow_html=True)
    st.caption("POWERED BY GROQ AI")

st.markdown("""
<h2 style="text-align:center">
⚡ AFXX AI INTERVIEW ASSISTANT ⚡
</h2>
""", unsafe_allow_html=True)

st.markdown("<p style='text-align:center'>Created by Afzhal</p>", unsafe_allow_html=True)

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
        "Qwen 3.8 27B"
    ],
    horizontal=True
)

model_mapping = {
    "OpenAI GPT-OSS 120B": "openai/gpt-oss-120b",
    "OpenAI GPT-OSS 20B": "openai/gpt-oss-20b",
    "Qwen 3.8 27B": "qwen/qwen3.8-27b"
}

selected_model = model_mapping[model_choice]

st.markdown("---")

if st.button("🚀 GENERATE INTERVIEW QUESTIONS"):
    try:
        key = st.secrets["GROQ_API_KEY"]
        client = Groq(api_key=key)

        prompt = f"""
Candidate Name: {name}
Education: {year}
College: {college}
Self Introduction: {intro}
Project Description: {project}

Job Role: {role}
Difficulty Level: {difficulty}

Generate exactly 5 professional interview questions.

Beginner:
Ask fundamental concepts and basic technical questions.

Intermediate:
Ask practical questions, coding questions and problem-solving questions.

Advanced:
Ask complex technical concepts, system design, architecture and optimization questions.

Include technical and scenario-based questions.
Number every question clearly.
Do not provide answers.
Make all questions relevant to the selected role and difficulty.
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
