import whisper
INTENTS = {
    "OPEN_APP": ["open", "launch", "start"],
    "CLOSE_APP": ["close", "exit", "terminate"],
    "TYPE_TEXT": ["type", "write"],
    "MOVE_MOUSE": ["move mouse", "cursor"]
}

model = whisper.load_model("base")
filename = "input.wav"

def speech_to_text(path):
    result = model.transcribe(path)
    return result["text"]

text = speech_to_text(filename)

def classify_intent(text: str):
    text = text.lower()
    for intent, keywords in INTENTS.items():
        for word in keywords:
            if word in text:
                return intent
    return "UNKNOWN"


APPS = ["chrome", "notepad", "calculator"]

def extract_entities(text: str):
    entities = {}
    for app in APPS:
        if app in text:
            entities["app"] = app
            break
    return entities
