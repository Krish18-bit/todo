import whisper
import sounddevice as sd
from scipy.io.wavfile import write
import subprocess
import pyttsx3
import time
import os

# =========================
# TEXT TO SPEECH
# =========================
engine = pyttsx3.init()
engine.setProperty("rate", 170)

def speak(text):
    print("[JARVIS]:", text)
    engine.say(text)
    engine.runAndWait()

# =========================
# AUDIO RECORDING
# =========================
def record_audio(filename="command.wav", duration=4):
    fs = 44100
    speak("Listening")
    audio = sd.rec(int(duration * fs), samplerate=fs, channels=1)
    sd.wait()
    write(filename, fs, audio)

# =========================
# SPEECH TO TEXT (WHISPER)
# =========================
model = whisper.load_model("base")

def speech_to_text():
    record_audio()
    result = model.transcribe("command.wav")
    text = result["text"].strip()
    print("[USER SAID]:", text)
    return text.lower()

# =========================
# CONFIG
# =========================
APPS = {
    "chrome": "chrome",
    "spotify": "spotify",
    "vscode": "code",
    "notepad": "notepad",
    "calculator": "calc",
    "file manager": "explorer",
    "whatsapp": "whatsapp"
}

INTENTS = {
    "OPEN_APP": ["open", "launch", "start"],
    "CLOSE_APP": ["close", "exit"],
}

# =========================
# INTELLIGENCE LAYER
# =========================
def classify_intent(text):
    for intent, keywords in INTENTS.items():
        for word in keywords:
            if word in text:
                return intent
    return "UNKNOWN"

def extract_entities(text, intent):
    entities = {}

    if intent == "OPEN_APP":
        for app in APPS:
            if app in text:
                entities["app"] = app

                if app == "chrome":
                    if "youtube" in text:
                        entities["url"] = "https://www.youtube.com"
                    elif "whatsapp" in text:
                        entities["url"] = "https://web.whatsapp.com"
                break

    return entities

# =========================
# EXECUTION LAYER
# =========================
def open_app(app, url=None):
    if not app:
        speak("Application not specified")
        return
    try:
        if app == "chrome" and url:
            subprocess.Popen([APPS[app], url])
        else:
            subprocess.Popen(APPS[app])
        speak(f"Opening {app}")
    except Exception as e:
        speak("Failed to open application")

def close_app(app):
    if not app:
        speak("Application not specified")
        return
    os.system(f"taskkill /f /im {app}.exe")
    speak(f"Closing {app}")

# =========================
# ROUTER
# =========================
def route_action(intent, entities):
    if intent == "OPEN_APP":
        open_app(entities.get("app"), entities.get("url"))
    elif intent == "CLOSE_APP":
        close_app(entities.get("app"))
    else:
        speak("I did not understand the command")

# =========================
# MAIN LOOP (VOICE ONLY)
# =========================
if __name__ == "__main__":
    speak("Jarvis is online")

    while True:
        text = speech_to_text()

        if "stop" in text or "exit" in text:
            speak("Shutting down")
            break

        intent = classify_intent(text)
        entities = extract_entities(text, intent)
        route_action(intent, entities)

        time.sleep(1)
