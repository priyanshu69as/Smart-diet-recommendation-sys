import os
import joblib
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

# Load dataset
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

dataset_path = os.path.join(
    BASE_DIR,
    "..",
    "dataset",
    "diet_dataset.csv"
)

# Read CSV
df = pd.read_csv(dataset_path)

# Print column names
print(df.columns)

# Label Encoders
gender_encoder = LabelEncoder()
activity_encoder = LabelEncoder()
recommendation_encoder = LabelEncoder()

# Encode categorical columns
df["Gender"] = gender_encoder.fit_transform(df["Gender"])

df["Physical_Activity_Level"] = activity_encoder.fit_transform(
    df["Physical_Activity_Level"]
)

df["Diet_Recommendation"] = recommendation_encoder.fit_transform(
    df["Diet_Recommendation"]
)

# Features
X = df[[
    "Age",
    "Gender",
    "Weight_kg",
    "Height_cm",
    "BMI",
    "Physical_Activity_Level",
    "Daily_Caloric_Intake",
    "Weekly_Exercise_Hours"
]]

# Target
y = df["Diet_Recommendation"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Create RandomForest model
model = RandomForestClassifier(
    n_estimators=200,
    random_state=42
)

# Train model
model.fit(X_train, y_train)

# Predictions
y_pred = model.predict(X_test)

# Accuracy
accuracy = accuracy_score(y_test, y_pred)

print(f"\nModel Accuracy: {accuracy * 100:.2f}%")

# Create trained_models folder
trained_model_path = os.path.join(
    BASE_DIR,
    "..",
    "trained_models"
)

os.makedirs(trained_model_path, exist_ok=True)

# Save model
joblib.dump(
    model,
    os.path.join(trained_model_path, "diet_model.pkl")
)

# Save encoders
joblib.dump(
    gender_encoder,
    os.path.join(trained_model_path, "gender_encoder.pkl")
)

joblib.dump(
    activity_encoder,
    os.path.join(trained_model_path, "activity_encoder.pkl")
)

joblib.dump(
    recommendation_encoder,
    os.path.join(trained_model_path, "recommendation_encoder.pkl")
)

print("\nModel saved successfully!")
print(activity_encoder.classes_)