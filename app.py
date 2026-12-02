
import streamlit as st
from groq import Groq

st.set_page_config(page_title="AFXX AI Interview Assistant")

st.title("AFXX AI INTERVIEW ASSISTANT")
st.caption("Created by Afzhal")

role = st.selectbox(
    "Job Role",
    ["Python Developer", "Java Developer", "Data Analyst", "Full Stack Developer"]
)

key = st.secrets["GROQ_API_KEY"]
client = Groq(api_key=key)
prompt ="generate 5 interview questions for the role of" + role

if st.button("Generate Response"):
  response = client.chat.completion.create(
    model = "openai-gpt-oss-120b",
    messages = [ {"role":"system","content":"you are a 10 years experienced technical interviewer"},{"role":"user","content":prompt}],temperature =0.7)
  output = response.choices[0].message.content
  st.write(output)


