import streamlit as st
import requests
from gtts import gTTS
import speech_recognition as sr
import tempfile

# ✅ Import languages
from utils.languages import SUPPORTED_LANGUAGES, ALL_LANGUAGES

# 🔁 Translate Function
def translate_text(text, source, target):
    url = "https://api.mymemory.translated.net/get"

    params = {
        "q": text,
        "langpair": f"{source}|{target}"
    }

    response = requests.get(url, params=params)
    data = response.json()

    return data['responseData']['translatedText']


# 🔊 Text to Speech (SAFE VERSION)
def text_to_speech(text, lang="en"):
    SUPPORTED_TTS = [
        "en", "hi", "te", "ta", "kn",
        "ml", "mr", "gu", "bn", "pa", "ur"
    ]

    if lang not in SUPPORTED_TTS:
        return None

    try:
        tts = gTTS(text=text, lang=lang)
        temp_file = tempfile.NamedTemporaryFile(delete=False, suffix=".mp3")
        tts.save(temp_file.name)
        return temp_file.name
    except:
        return None


# 🎨 UI Setup
st.set_page_config(page_title="🌍 AI Translator", layout="centered")

st.markdown("""
    <h1 style='text-align:center; color:#4CAF50;'>🌍 AI Language Translator</h1>
    <p style='text-align:center;'>Translate text across Indian & global languages with voice support</p>
""", unsafe_allow_html=True)


# 🎤 Voice Input
audio_file = st.audio_input("🎤 Speak here")

if audio_file is not None:
    st.audio(audio_file)

    recognizer = sr.Recognizer()

    with tempfile.NamedTemporaryFile(delete=False) as temp_audio:
        temp_audio.write(audio_file.read())
        temp_audio_path = temp_audio.name

    try:
        with sr.AudioFile(temp_audio_path) as source:
            audio = recognizer.record(source)
            text = recognizer.recognize_google(audio)
            st.session_state["input_text"] = text
            st.success(f"🗣 Recognized: {text}")
    except:
        st.error("❌ Could not understand audio")


# 📝 Text Input
text = st.text_area(
    "✍ Enter text",
    value=st.session_state.get("input_text", "")
)

# 🌐 Language Selection
col1, col2 = st.columns(2)

with col1:
    source_lang = st.selectbox(
        "🌐 Source Language",
        list(ALL_LANGUAGES.keys())
    )

with col2:
    target_lang = st.selectbox(
        "🎯 Target Language",
        list(ALL_LANGUAGES.keys())
    )

# 🔁 Translate Button
if st.button("🚀 Translate"):
    if text.strip() != "":
        with st.spinner("🔄 Translating..."):
            translated = translate_text(
                text,
                ALL_LANGUAGES[source_lang],
                ALL_LANGUAGES[target_lang]
            )

        st.markdown("### 🌐 Translated Text")
        st.success(translated)

        # 🔊 AUDIO (ONLY IF SUPPORTED)
        audio_path = None

        if ALL_LANGUAGES[target_lang] in SUPPORTED_LANGUAGES.values():
            audio_path = text_to_speech(
                translated,
                ALL_LANGUAGES[target_lang]
            )

        if audio_path:
            st.audio(audio_path)
        else:
            st.warning("🔊 Audio not available for this language")

        # 📋 Copy Output
        st.code(translated)

    else:
        st.warning("⚠️ Please enter or speak text")