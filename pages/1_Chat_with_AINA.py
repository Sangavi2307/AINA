

import hashlib
import streamlit as st

from src.ai.ai_manager import ask_aina
from src.memory.profile_manager import get_profile
from src.voice.speech_to_text import transcribe_audio
from src.voice.text_to_speech import convert_text_to_speech


st.set_page_config(
    page_title="Chat with AINA",
    page_icon="🤖",
    layout="wide"
)

st.title("💬 Chat with AINA")
st.caption("Your personal AI career assistant")

# -----------------------------
# SESSION STATE
# -----------------------------

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "last_audio_hash" not in st.session_state:
    st.session_state.last_audio_hash = None

if "aina_audio" not in st.session_state:
    st.session_state.aina_audio = None

if "voice_language" not in st.session_state:
    st.session_state.voice_language = "Tamil"


# -----------------------------
# LANGUAGE SELECTION
# -----------------------------

st.subheader("🎙️ Voice Settings")

voice_language = st.selectbox(
    "Choose AINA's speaking language",
    ["Tamil", "English"],
    index=0 if st.session_state.voice_language == "Tamil" else 1
)

st.session_state.voice_language = voice_language


# -----------------------------
# DISPLAY CHAT HISTORY
# -----------------------------

for message in st.session_state.chat_history:

    with st.chat_message(message["role"]):
        st.write(message["content"])

        if message["role"] == "assistant" and message.get("provider"):
            st.caption(f"AI provider: {message['provider']}")


# -----------------------------
# CHAT FUNCTION
# -----------------------------

def chat_with_aina(user_input):

    if not user_input or not user_input.strip():
        return

    st.session_state.chat_history.append({
        "role": "user",
        "content": user_input
    })

    with st.chat_message("user"):
        st.write(user_input)

    try:
        profile = get_profile()

        conversation_history = ""

        for message in st.session_state.chat_history[:-1]:
            conversation_history += (
                f"{message['role'].upper()}: "
                f"{message['content']}\n"
            )

        language_instruction = (
            "Reply in Tamil. Use natural, simple Tamil."
            if st.session_state.voice_language == "Tamil"
            else "Reply in English using clear, simple language."
        )

        prompt = f"""
You are AINA AI, a personal AI career assistant.

Your purpose:
- Help with career development.
- Help with resumes and job applications.
- Explain AI and automation concepts.
- Help the user understand technical topics.
- Support natural conversations.

USER PROFILE:
{profile}

CONVERSATION HISTORY:
{conversation_history}

LANGUAGE INSTRUCTION:
{language_instruction}

IMPORTANT RULES:
- Support Tamil and English conversations.
- Understand mixed Tamil-English (Tanglish) where possible.
- Never invent qualifications, skills or work experience.
- Give beginner-friendly explanations.
- Be friendly, helpful and professional.
- Keep answers clear and easy to understand.

CURRENT USER MESSAGE:
{user_input}
"""

        with st.chat_message("assistant"):

            with st.spinner("AINA is thinking..."):

                answer, provider = ask_aina(prompt)

            if not answer:
                raise RuntimeError("AINA returned an empty response.")

            st.write(answer)
            st.caption(f"AI provider: {provider}")

            # Save assistant response
            st.session_state.chat_history.append({
                "role": "assistant",
                "content": answer,
                "provider": provider
            })

            # Generate AINA's spoken response
            try:
                with st.spinner("AINA is preparing her voice..."):

                    audio_bytes = convert_text_to_speech(
                        answer,
                        language=st.session_state.voice_language
                    )

                st.session_state.aina_audio = audio_bytes

                st.audio(
                    audio_bytes,
                    format="audio/mp3"
                )

                st.caption("🔊 AINA's voice response")

            except Exception as voice_error:
                st.warning(
                    f"Text response is ready, but voice generation failed: {voice_error}"
                )

    except Exception as error:

        st.error(f"AINA connection error: {error}")


# -----------------------------
# TEXT CHAT
# -----------------------------

st.divider()
st.subheader("💬 Send a Text Message")

user_input = st.chat_input(
    "Type your message to AINA..."
)

if user_input:
    chat_with_aina(user_input)


# -----------------------------
# VOICE CHAT
# -----------------------------

st.divider()
st.subheader("🎤 Talk to AINA")

st.write(
    "Record your message in Tamil or English. "
    "AINA will understand your voice and reply with text and speech."
)

audio_file = st.audio_input(
    "Record your voice message"
)

if audio_file is not None:

    st.audio(audio_file)

    if st.button(
        "🚀 Send Voice Message to AINA",
        use_container_width=True
    ):

        audio_bytes = audio_file.getvalue()

        audio_hash = hashlib.sha256(
            audio_bytes
        ).hexdigest()

        if audio_hash == st.session_state.last_audio_hash:

            st.info("This voice message has already been processed.")

        else:

            try:
                with st.spinner("AINA is listening..."):

                    transcript = transcribe_audio(
                        audio_bytes,
                        mime_type=audio_file.type or "audio/wav",
                        language=st.session_state.voice_language
                    )

                if not transcript.strip():
                    raise RuntimeError(
                        "AINA could not recognize your speech."
                    )

                st.success("AINA understood your message!")

                st.write("**Your voice message:**")
                st.write(transcript)

                st.session_state.last_audio_hash = audio_hash

                chat_with_aina(transcript)

            except Exception as error:

                st.error(
                    f"Voice processing error: {error}"
                )


# -----------------------------
# CLEAR CHAT
# -----------------------------

st.divider()

if st.button("🗑️ Clear Chat History"):

    st.session_state.chat_history = []
    st.session_state.last_audio_hash = None
    st.session_state.aina_audio = None

    st.rerun()
