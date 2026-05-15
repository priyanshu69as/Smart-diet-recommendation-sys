from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from passlib.context import CryptContext

router = APIRouter()

# Password hashing
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# Fake database
users_db = {}


class UserSignup(BaseModel):
    username: str
    password: str


class UserLogin(BaseModel):
    username: str
    password: str


# SIGNUP
@router.post("/signup")
def signup(user: UserSignup):

    if user.username in users_db:
        raise HTTPException(
            status_code=400,
            detail="User already exists"
        )

    hashed_password = pwd_context.hash(user.password)

    users_db[user.username] = hashed_password

    return {
        "message": "User registered successfully"
    }


# LOGIN
@router.post("/login")
def login(user: UserLogin):

    if user.username not in users_db:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    stored_password = users_db[user.username]

    if not pwd_context.verify(
        user.password,
        stored_password
    ):
        raise HTTPException(
            status_code=401,
            detail="Invalid password"
        )

    return {
        "message": "Login successful"
    }