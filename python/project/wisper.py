import sounddevice as sd
import numpy as np
import scipy.io.wavfile as wav
import whisper

SAMPLE_RATE = 16000
DURATION = 5
FILENAME = "input.wav"

print("🎙 Speak now...")

audio = sd.rec(int(DURATION * SAMPLE_RATE),
               samplerate=SAMPLE_RATE,
               channels=1,
               dtype="int16")
sd.wait()

wav.write(FILENAME, SAMPLE_RATE, audio)



model = whisper.load_model("base")  # small / base / medium

result = model.transcribe("input.wav")

text = result["text"]
print("Recognized Text:", text)

