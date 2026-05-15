from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()


class CaloriesData(BaseModel):
    age: int
    gender: str
    weight: float
    height: float
    activity_level: str


@router.post("/calories")
def calculate_calories(data: CaloriesData):

    gender = data.gender.lower()

    # Calculate BMR
    if gender == "male":

        bmr = (
            10 * data.weight
            + 6.25 * data.height
            - 5 * data.age
            + 5
        )

    else:

        bmr = (
            10 * data.weight
            + 6.25 * data.height
            - 5 * data.age
            - 161
        )

    activity = data.activity_level.lower()

    # Activity multipliers
    if activity == "sedentary":
        calories = bmr * 1.2

    elif activity == "moderate":
        calories = bmr * 1.55

    else:
        calories = bmr * 1.9

    calories = round(calories, 2)

    return {

        "Maintenance Calories": calories,

        "Weight Loss Calories": round(
            calories - 500,
            2
        ),

        "Weight Gain Calories": round(
            calories + 500,
            2
        )
    }