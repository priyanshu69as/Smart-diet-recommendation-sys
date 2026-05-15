import os
import joblib
import pandas as pd

# Base directory
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Path to trained_models folder
trained_model_path = os.path.join(
    BASE_DIR,
    "..",
    "trained_models"
)

# Load model
model = joblib.load(
    os.path.join(trained_model_path, "diet_model.pkl")
)

# Load encoders
gender_encoder = joblib.load(
    os.path.join(trained_model_path, "gender_encoder.pkl")
)

activity_encoder = joblib.load(
    os.path.join(trained_model_path, "activity_encoder.pkl")
)

recommendation_encoder = joblib.load(
    os.path.join(trained_model_path, "recommendation_encoder.pkl")
)

def predict_diet(data):

    # Encode input data
    gender = gender_encoder.transform([data.gender])[0]

    activity = activity_encoder.transform(
        [data.activity_level]
    )[0]

    # Create dataframe
    input_data = pd.DataFrame([{
        "Age": data.age,
        "Gender": gender,
        "Weight_kg": data.weight,
        "Height_cm": data.height,
        "BMI": data.bmi,
        "Physical_Activity_Level": activity,
        "Daily_Caloric_Intake": data.daily_calories,
        "Weekly_Exercise_Hours": data.weekly_exercise
    }])

    # Prediction
    prediction = model.predict(input_data)[0]

    # Decode prediction
    result = recommendation_encoder.inverse_transform(
        [prediction]
    )[0]

    return result