import speech_recognition as sr
from gtts import gTTS

def speech_to_text():
    recognizer = sr.Recognizer()

    with sr.Microphone() as source:
        audio = recognizer.listen(source)

    try:
        return recognizer.recognize_google(audio)
    except:
        return "Could not understand audio"

def text_to_speech(text, lang="en"):
    tts = gTTS(text=text, lang=lang)
    file_path = "output.mp3"
    tts.save(file_path)
    return file_path
