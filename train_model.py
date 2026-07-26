import pandas as pd
import joblib
import os

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import accuracy_score

# Load dataset
data = pd.read_csv("dataset/german_credit_cleaned.csv")

print("Dataset Columns:")
print(data.columns)

# Target column
target = "target"

if target not in data.columns:
    print("Target column not found!")
    print("Available columns:", data.columns.tolist())
    exit()

# Encode categorical columns
encoders = {}

for column in data.select_dtypes(include=["object"]).columns:

    encoder = LabelEncoder()

    data[column] = encoder.fit_transform(
        data[column].astype(str)
    )

    encoders[column] = encoder

# Split data
X = data.drop(target, axis=1)
y = data[target]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Model
model = RandomForestClassifier(
    n_estimators=200,
    random_state=42
)

model.fit(X_train, y_train)

# Prediction
prediction = model.predict(X_test)

accuracy = accuracy_score(y_test, prediction)

print("Model Accuracy:", accuracy * 100)

# Create models folder
os.makedirs("models", exist_ok=True)

# Save files
joblib.dump(model, "models/credit_model.pkl")
joblib.dump(encoders, "models/encoders.pkl")
joblib.dump(X.columns.tolist(), "models/features.pkl")

print("Model saved successfully!")