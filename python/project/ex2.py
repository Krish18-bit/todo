import sounddevice as sd
import numpy as np
import librosa
import scipy.io.wavfile as wav

# Parameters
SAMPLE_RATE = 44100
DURATION = 5
FILENAME = "voice_input.wav"

print("Recording... Speak now")

audio = sd.rec(int(SAMPLE_RATE * DURATION),
               samplerate=SAMPLE_RATE,
               channels=1,
               dtype='float32')

sd.wait()

wav.write(FILENAME, SAMPLE_RATE, audio)
print("Recording complete")

# Load audio
y, sr = librosa.load(FILENAME, sr=SAMPLE_RATE)

# Extract MFCC + Delta
mfcc = librosa.feature.mfcc(y=y, sr=sr, n_mfcc=40)
mfcc_delta = librosa.feature.delta(mfcc)

# Final feature vector
features = np.hstack([
    np.mean(mfcc, axis=1),
    np.mean(mfcc_delta, axis=1)
])

print("Feature vector shape:", features.shape)
print("MFCC-based features extracted successfully.")
