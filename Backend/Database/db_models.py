from sqlalchemy import Column, Integer, String, Float
from Database.database import Base

class UserDiet(Base):
    __tablename__ = "user_diet"

    id = Column(Integer, primary_key=True, index=True)

    age = Column(Integer)
    gender = Column(String)
    weight = Column(Float)
    height = Column(Float)
    bmi = Column(Float)

    activity_level = Column(String)

    daily_calories = Column(Float)
    weekly_exercise = Column(Float)

    recommendation = Column(String)