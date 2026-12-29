
import hashlib
import streamlit as st

from src.ai.ai_manager import ask_aina
from src.memory.profile_manager import get_profile
from src.voice.speech_to_text import transcribe_audio
from src.voice.text_to_speech import generate_speech


st.title("💬 Chat with AINA")
st.caption("Your personal AI assistant — Chat, Speak and Listen")

# --------------------------------------------------
# 1. SESSION STATE
# --------------------------------------------------

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "last_voice_hash" not in st.session_state:
    st.session_state.last_voice_hash = None


# --------------------------------------------------
# 2. VOICE SETTINGS
# --------------------------------------------------

st.subheader("🎙️ Talk with AINA")

voice_language = st.selectbox(
    "Choose AINA's speaking language",
    ["Tamil", "English"],
    key="aina_voice_language"
)

voice_enabled = st.toggle(
    "AINA should speak its answers",
    value=True
)

st.caption(
    "You can speak in Tamil, English or mixed Tamil-English. "
    "Choose Tamil or English for AINA's spoken replies."
)


# --------------------------------------------------
# 3. DISPLAY CHAT HISTORY
# --------------------------------------------------

for message in st.session_state.chat_history:

    with st.chat_message(message["role"]):

        st.write(message["content"])

        if message["role"] == "assistant":

            if message.get("provider"):
                st.caption(f"AI provider: {message['provider']}")

            if message.get("audio"):
                st.audio(
                    message["audio"],
                    format="audio/mp3"
                )


# --------------------------------------------------
# 4. FUNCTION TO CHAT WITH AINA
# --------------------------------------------------

def chat_with_aina(user_message):

    st.session_state.chat_history.append({
        "role": "user",
        "content": user_message
    })

    profile = get_profile()

    context = f"""
You are AINA AI, a personal AI career assistant.

User profile:
{profile}

Your responsibilities:
- Help with resumes and job applications.
- Explain AI, automation and technical topics.
- Help with career planning and interview preparation.
- Answer general questions naturally.

Language instructions:
- Respond in the same language as the user.
- Support Tamil, English and mixed Tamil-English.
- Keep answers clear and friendly.

Important rules:
- Never invent qualifications or experience.
- Use the user's profile when relevant.
- Do not claim to have completed actions you have not performed.
- Be helpful and conversational.

Conversation history:
"""

    # Include previous conversation messages
    for message in st.session_state.chat_history[:-1]:
        context += f"\n{message['role']}: {message['content']}"

    context += f"\nUser: {user_message}\nAINA:"

    with st.chat_message("user"):
        st.write(user_message)

    with st.chat_message("assistant"):

        try:
            with st.spinner("AINA is thinking..."):

                answer, provider = ask_aina(context)

            if not answer or not answer.strip():
                raise ValueError("AINA returned an empty response.")

            st.write(answer)
            st.caption(f"AI provider: {provider}")

            # Generate spoken answer
            audio_bytes = None

            if voice_enabled:

                try:
                    with st.spinner("AINA is preparing its voice..."):

                        audio_bytes = generate_speech(
                            answer,
                            language=voice_language
                        )

                    if audio_bytes:
                        st.audio(
                            audio_bytes,
                            format="audio/mp3"
                        )

                except Exception as voice_error:
                    st.warning(
                        "AINA answered in text, but voice playback "
                        f"could not be generated: {voice_error}"
                    )

            # Save assistant response
            st.session_state.chat_history.append({
                "role": "assistant",
                "content": answer,
                "provider": provider,
                "audio": audio_bytes
            })

        except Exception as error:

            st.error(f"AI connection error: {error}")


# --------------------------------------------------
# 5. TEXT INPUT
# --------------------------------------------------

user_input = st.chat_input(
    "Type your message to AINA..."
)

if user_input:
    chat_with_aina(user_input)


# --------------------------------------------------
# 6. VOICE INPUT
# --------------------------------------------------

st.divider()

st.subheader("🎤 Speak to AINA")

audio_file = st.audio_input(
    "Record your voice message",
    key="aina_microphone"
)

if audio_file is not None:

    audio_bytes = audio_file.getvalue()

    # Avoid processing the same recording repeatedly
    audio_hash = hashlib.sha256(audio_bytes).hexdigest()

    if audio_hash != st.session_state.last_voice_hash:

        st.audio(audio_bytes, format=audio_file.type or "audio/wav")

        if st.button("Send Voice Message to AINA"):

            try:
                with st.spinner("AINA is listening..."):

                    recognized_text = transcribe_audio(
                        audio_bytes,
                        mime_type=audio_file.type or "audio/wav",
                        language=voice_language
                    )

                if not recognized_text.strip():
                    st.warning("AINA could not understand your recording.")

                else:
                    st.session_state.last_voice_hash = audio_hash

                    st.success("AINA understood your voice!")

                    st.write("**Your spoken message:**")
                    st.write(recognized_text)

                    chat_with_aina(recognized_text)

            except Exception as error:
                st.error(f"Voice assistant error: {error}")

    else:
        st.info("This voice recording has already been processed.")
