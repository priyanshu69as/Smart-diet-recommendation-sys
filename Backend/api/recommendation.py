from fastapi import APIRouter
from pydantic import BaseModel

from pipeline.prediction_pipeline import run_prediction
from pipeline.recommendation_pipeline import generate_response

from Database.database import SessionLocal
from Database.crud import save_recommendation, get_history

router = APIRouter()


class UserData(BaseModel):
    age: int
    gender: str
    weight: float
    height: float
    bmi: float
    activity_level: str
    daily_calories: float
    weekly_exercise: float


@router.post("/predict")
def get_recommendation(data: UserData):

    print("Frontend successfully connected!")

    # Run prediction pipeline
    recommendation = run_prediction(data)

    # Generate final response
    response = generate_response(recommendation)

    # Database session
    db = SessionLocal()

    # Save prediction
    save_recommendation(db, data, recommendation)

    db.close()

    return response


@router.get("/history")
def history():

    db = SessionLocal()

    data = get_history(db)

    result = []

    for item in data:

        result.append({
            "id": item.id,
            "age": item.age,
            "gender": item.gender,
            "weight": item.weight,
            "height": item.height,
            "bmi": item.bmi,
            "activity_level": item.activity_level,
            "daily_calories": item.daily_calories,
            "weekly_exercise": item.weekly_exercise,
            "recommendation": item.recommendation
        })

    db.close()

    return result
