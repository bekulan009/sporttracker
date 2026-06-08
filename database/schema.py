from pydantic import BaseModel, EmailStr
from typing import Optional
from .models import SportType
from datetime import date, datetime


class UserProfileInputSchema(BaseModel):
    first_name: str
    last_name: str
    username: str
    email: EmailStr
    password: str
    age: Optional[int] = None


class UserProfileOutSchema(BaseModel):
    id: int
    first_name: str
    last_name: str
    username: str
    email: EmailStr
    age: Optional[int]
    date_register: date


class UserLoginSchema(BaseModel):
    username: str
    password: str


class WorkoutInputSchema(BaseModel):
    sport_type: SportType
    duration_minutes: int
    calories_burned: Optional[float] = None
    notes: Optional[str] = None
    workout_date: Optional[date] = None


class WorkoutOutSchema(BaseModel):
    id: int
    user_id: int
    sport_type: SportType
    duration_minutes: int
    calories_burned: Optional[float]
    notes: Optional[str]
    workout_date: date
    created_at: datetime


class StatsOutSchema(BaseModel):
    total_workouts: int
    total_minutes: int
    total_calories: float
    favorite_sport: Optional[str]