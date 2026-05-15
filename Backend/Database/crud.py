from sqlalchemy.orm import Session
from Database.db_models import UserDiet


def save_recommendation(db: Session, data, recommendation):

    new_entry = UserDiet(
        age=data.age,
        gender=data.gender,
        weight=data.weight,
        height=data.height,
        bmi=data.bmi,
        activity_level=data.activity_level,
        daily_calories=data.daily_calories,
        weekly_exercise=data.weekly_exercise,
        recommendation=recommendation
    )

    db.add(new_entry)
    db.commit()
    db.refresh(new_entry)

    return new_entry
def get_history(db):
    return db.query(UserDiet).all()