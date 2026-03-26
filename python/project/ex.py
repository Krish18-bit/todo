import sounddevice as sd
import numpy as np
import scipy.io.wavfile as wav

# Audio parameters
SAMPLE_RATE = 44100   # Standard sample rate
DURATION = 5          # Recording duration in seconds
OUTPUT_FILE = "user_voice.wav"

print("Recording started... Speak now.")

# Record audio
audio_data = sd.rec(
    int(DURATION * SAMPLE_RATE),
    samplerate=SAMPLE_RATE,
    channels=1,
    dtype='int16'
)

sd.wait()  # Wait until recording is finished

# Save audio file
wav.write(OUTPUT_FILE, SAMPLE_RATE, audio_data)

print("Recording finished.")
print(f"Audio saved as {OUTPUT_FILE}")

sd.play(audio_data,SAMPLE_RATE)
sd.wait()
print("playback is finished")
