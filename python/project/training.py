import pandas as pd
import numpy as np
import joblib
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score

data1  = pd.read_csv("Male_features.csv")
data2 = pd.read_csv("Female_features.csv")

combined_data = pd.concat([data1,data2],ignore_index=True)

X = combined_data.drop("label",axis= 1)
y = combined_data["label"]

NUM_MFCC = X.shape[1]

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)


x_train,X_test,y_train,Y_test = train_test_split(
    X_scaled, y,test_size=0.2,random_state= 42 ,stratify=y
)

model = SVC(kernel="rbf",C=10,gamma="scale",probability=True)
model.fit(x_train,y_train)


accuracy = accuracy_score(Y_test,model.predict(X_test))
print("training is completed ")
print("accuracy = ",round(accuracy*100,2),"%")

joblib.dump(model, "emotion.pkl")
joblib.dump(scaler,"scaler.pkl")
joblib.dump(NUM_MFCC,"MFCC_COUNT.pkl")
print("model , scaler and mfcc count saved successfully")