import pandas as pd
import numpy as np
import sounddevice as sd
import librosa
from sklearn.model_selection import train_test_split
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score



# 1. LOAD FEATURE DATASET (CSV)


csv_path = "Male_features.csv"   
data = pd.read_csv(csv_path)

if "label" not in data.columns:
    raise ValueError("CSV must contain a 'label' column")

X = data.drop("label", axis=1)
y = data["label"]

print("Dataset loaded:", X.shape)


# 2. TRAIN MODEL


X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

model = SVC(kernel="rbf", C=10, gamma="scale", probability=True)
model.fit(X_train, y_train)

print("Model trained successfully")
print("Accuracy:", accuracy_score(y_test, model.predict(X_test)))


# 3. RECORD VOICE


SAMPLE_RATE = 22050
DURATION = 5 # seconds


print("\nSpeak now...")

audio = sd.rec(
    int(DURATION * SAMPLE_RATE),
    samplerate=SAMPLE_RATE,
    channels=1,
    dtype="float32"
)
sd.wait()

audio = audio.flatten()

# 4. EXTRACT MFCC FEATURES


mfcc = librosa.feature.mfcc(y=audio, sr=SAMPLE_RATE, n_mfcc=58)
mfcc_mean = np.mean(mfcc.T, axis=0)

# Match training shape
mfcc_mean = mfcc_mean.reshape(1, -1)


# 5. PREDICT EMOTION


prediction = model.predict(mfcc_mean)
confidence = np.max(model.predict_proba(mfcc_mean))

print("\nPredicted Emotion:", prediction[0])
print("Confidence:", round(confidence * 100, 2), "%")
