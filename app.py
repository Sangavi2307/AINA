import streamlit as st
from google import genai
from google.genai import types
from gtts import gTTS
from io import BytesIO
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
import html

st.set_page_config(page_title="AINA AI", page_icon="🤖")
st.title("🤖 AINA AI")
st.caption("Pesalam, type pannalam, resume create pannalam")

if "GEMINI_API_KEY" not in st.secrets:
    st.error("API key podala da. Streamlit Secrets la GEMINI_API_KEY podu.")
    st.stop()

client = genai.Client(api_key=st.secrets["GEMINI_API_KEY"])

PROFILE = """MCA 2027, CGPA 8.5, Chennai.
Skills: Python, SQL, n8n, Gemini API, Prompt Engineering, HTML, CSS, JavaScript, Git, GitHub, Vercel.
Projects: Email Automation using n8n and Gemini, MediLens AI medicine scanner, FoodChef live website foodchef-website.vercel.app, Insurance Fraud Detection ML model."""

def ask(prompt, audio=None):
    system = f"""You are AINA AI, my personal career agent.
Reply in Tamil script mixed with English words if I speak Tamil or Tanglish. Reply in English if I speak English.
My profile: {PROFILE}
Never invent skills or experience.
If I ask to create a resume for a role or paste a job description, give ATS match score, matching skills, missing skills, then a customised ATS-friendly one-page resume using only my profile."""
    parts = [system + "\nUser: " + prompt]
    if audio:
        parts.append(types.Part.from_bytes(data=audio, mime_type="audio/wav"))
        parts[0] += "\nListen to my voice message and reply to it."
    return client.models.generate_content(model="gemini-2.5-flash", contents=parts).text

def speak(text):
    lang = "ta" if any("\u0b80" <= c <= "\u0bff" for c in text) else "en"
    buf = BytesIO()
    gTTS(text[:500], lang=lang).write_to_fp(buf)
    st.audio(buf.getvalue(), format="audio/mp3", autoplay=True)

def make_pdf(text):
    buf = BytesIO()
    styles = getSampleStyleSheet()
    story = []
    for line in text.split("\n"):
        if line.strip():
            story.append(Paragraph(html.escape(line), styles["Normal"]))
            story.append(Spacer(1, 6))
    SimpleDocTemplate(buf).build(story)
    return buf.getvalue()

if "messages" not in st.session_state:
    st.session_state.messages = []
if "last_reply" not in st.session_state:
    st.session_state.last_reply = ""

for m in st.session_state.messages:
    st.chat_message(m["role"]).write(m["content"])

audio = st.audio_input("🎤 AINA kitta pesu da")
if audio and st.button("Voice anuppu"):
    with st.spinner("AINA kekura..."):
        reply = ask("Voice message", audio.getvalue())
    st.session_state.messages.append({"role": "assistant", "content": reply})
    st.session_state.last_reply = reply
    st.rerun()

prompt = st.chat_input("Illa inga type pannu... JD paste pannalam")
if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.spinner("AINA yosikura..."):
        reply = ask(prompt)
    st.session_state.messages.append({"role": "assistant", "content": reply})
    st.session_state.last_reply = reply
    st.rerun()

if st.session_state.last_reply:
    speak(st.session_state.last_reply)
    st.download_button("📄 PDF download", make_pdf(st.session_state.last_reply), "AINA_Resume.pdf")
