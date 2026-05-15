from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()


class BMIData(BaseModel):
    weight: float
    height: float


@router.post("/bmi")
def calculate_bmi(data: BMIData):

    # Convert cm to meters
    height_in_meter = data.height / 100

    bmi = data.weight / (height_in_meter ** 2)

    bmi = round(bmi, 2)

    category = ""

    if bmi < 18.5:
        category = "Underweight"

    elif bmi < 25:
        category = "Normal Weight"

    elif bmi < 30:
        category = "Overweight"

    else:
        category = "Obese"

    return {
        "BMI": bmi,
        "Category": category
    }