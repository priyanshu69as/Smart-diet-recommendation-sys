from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from api.auth import router as auth_router
from api.bmi import router as bmi_router
from api.bmr import router as bmr_router
from api.calories import router as calories_router

from api.recommendation import router as recommendation_router

from Database.database import Base, engine
from Database.db_models import UserDiet

# Create database tables
Base.metadata.create_all(bind=engine)

# FastAPI app
app = FastAPI(debug=True)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routes

app.include_router(recommendation_router)
app.include_router(auth_router)
app.include_router(bmi_router)
app.include_router(bmr_router)
app.include_router(calories_router)


# Home route
@app.get("/")
def home():
    return {
        "message": "Smart Diet Recommendation System API Running Successfully"
    }