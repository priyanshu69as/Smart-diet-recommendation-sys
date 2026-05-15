from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()


class BMRData(BaseModel):
    age: int
    gender: str
    weight: float
    height: float


@router.post("/bmr")
def calculate_bmr(data: BMRData):

    gender = data.gender.lower()

    # Male BMR
    if gender == "male":

        bmr = (
            10 * data.weight
            + 6.25 * data.height
            - 5 * data.age
            + 5
        )

    # Female BMR
    else:

        bmr = (
            10 * data.weight
            + 6.25 * data.height
            - 5 * data.age
            - 161
        )

    bmr = round(bmr, 2)

    return {
        "BMR": bmr,
        "Unit": "Calories/day"
    }