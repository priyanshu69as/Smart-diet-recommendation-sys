import pandas as pd
from sklearn.preprocessing import LabelEncoder
import joblib


def preprocess_data():

    # Load dataset
    data = pd.read_csv("../../Dataset/diet_recommendations_dataset.csv")

    # Remove missing values
    data = data.dropna()

    # Create encoders
    gender_encoder = LabelEncoder()
    disease_encoder = LabelEncoder()
    activity_encoder = LabelEncoder()
    cuisine_encoder = LabelEncoder()
    recommendation_encoder = LabelEncoder()

    # Encode categorical columns
    data["Gender"] = gender_encoder.fit_transform(data["Gender"])

    data["Disease_Type"] = disease_encoder.fit_transform(
        data["Disease_Type"]
    )

    data["Physical_Activity_Level"] = activity_encoder.fit_transform(
        data["Physical_Activity_Level"]
    )

    data["Preferred_Cuisine"] = cuisine_encoder.fit_transform(
        data["Preferred_Cuisine"]
    )

    data["Diet_Recommendation"] = recommendation_encoder.fit_transform(
        data["Diet_Recommendation"]
    )

    # Input features
    X = data[
        [
            "Age",
            "Gender",
            "Weight_kg",
            "Height_cm",
            "BMI",
            "Physical_Activity_Level",
            "Daily_Caloric_Intake",
            "Weekly_Exercise_Hours"
        ]
    ]

    # Output target
    y = data["Diet_Recommendation"]

    # Save encoder
    joblib.dump(
        recommendation_encoder,
        "../../trained_models/recommendation_encoder.pkl"
    )

    return X, y, recommendation_encoder


# Test preprocessing
if __name__ == "__main__":

    X, y, encoder = preprocess_data()

    print("Features:")
    print(X.head())

    print("\nTarget:")
    print(y.head())