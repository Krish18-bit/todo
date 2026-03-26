import numpy as np
import librosa
import sounddevice as sd
import joblib

# LOAD TRAINED OBJECTS

mod = joblib.load("emotion_model.pkl")
sc = joblib.load("scaler.pkl")
NUM_MFCC = joblib.load("mfcc_count.pkl")


# RECORD AUDIO

sample_rate = 22050
duration = 5

print(".... Speak now....")

audio = sd.rec(int(duration * sample_rate),
               samplerate=sample_rate,
               channels=1,
               dtype='float32')
sd.wait()

audio = audio.flatten()

# FEATURE EXTRACTION

mfcc = librosa.feature.mfcc(y=audio, sr=sample_rate, n_mfcc=NUM_MFCC)
mfcc_mean = np.mean(mfcc.T, axis=0)
mfcc_mean = mfcc_mean.reshape(1, -1)

# Scale using SAME scaler
mfcc_scaled = sc.transform(mfcc_mean)

# PREDICTION

prediction = mod.predict(mfcc_scaled)
confidence = mod.predict_proba(mfcc_scaled).max()

print("\nPredicted Emotion:", prediction[0])
print("Confidence:", round(confidence * 100, 2), "%")
