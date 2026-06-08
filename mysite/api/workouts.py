from fastapi import APIRouter, HTTPException, Depends
from database.db import SessionLocal
from database.models import Workout, SportType
from database.schema import WorkoutInputSchema, WorkoutOutSchema, StatsOutSchema
from sqlalchemy.orm import Session
from mysite.api.auth import get_current_user
from database.models import UserProfile
from datetime import date

workout_router = APIRouter(prefix='/workouts', tags=['workouts'])


async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()



@workout_router.post('/', response_model=WorkoutOutSchema)
async def create_workout(
        workout: WorkoutInputSchema,
        db: Session = Depends(get_db),
        current_user: UserProfile = Depends(get_current_user)
):
    new_workout = Workout(
        user_id=current_user.id,
        sport_type=workout.sport_type,
        duration_minutes=workout.duration_minutes,
        calories_burned=workout.calories_burned,
        notes=workout.notes,
        workout_date=workout.workout_date or date.today(),
    )
    db.add(new_workout)
    db.commit()
    db.refresh(new_workout)
    return new_workout



@workout_router.get('/', response_model=list[WorkoutOutSchema])
async def get_workouts(
        db: Session = Depends(get_db),
        current_user: UserProfile = Depends(get_current_user)
):
    workouts = db.query(Workout).filter(Workout.user_id == current_user.id).all()
    return workouts



@workout_router.get('/{workout_id}', response_model=WorkoutOutSchema)
async def get_workout(
        workout_id: int,
        db: Session = Depends(get_db),
        current_user: UserProfile = Depends(get_current_user)
):
    workout = db.query(Workout).filter(
        Workout.id == workout_id,
        Workout.user_id == current_user.id
    ).first()
    if not workout:
        raise HTTPException(status_code=404, detail="Тренировка табылган жок")
    return workout



@workout_router.delete('/{workout_id}', response_model=dict)
async def delete_workout(
        workout_id: int,
        db: Session = Depends(get_db),
        current_user: UserProfile = Depends(get_current_user)
):
    workout = db.query(Workout).filter(
        Workout.id == workout_id,
        Workout.user_id == current_user.id
    ).first()
    if not workout:
        raise HTTPException(status_code=404, detail="Тренировка табылган жок")
    db.delete(workout)
    db.commit()
    return {"message": "Тренировка өчүрүлдү"}



@workout_router.get('/stats/me', response_model=StatsOutSchema)
async def get_stats(
        db: Session = Depends(get_db),
        current_user: UserProfile = Depends(get_current_user)
):
    workouts = db.query(Workout).filter(Workout.user_id == current_user.id).all()

    total_workouts = len(workouts)
    total_minutes = sum(w.duration_minutes for w in workouts)
    total_calories = sum(w.calories_burned or 0 for w in workouts)


    if workouts:
        sport_counts = {}
        for w in workouts:
            sport_counts[w.sport_type] = sport_counts.get(w.sport_type, 0) + 1
        favorite_sport = max(sport_counts, key=sport_counts.get)
    else:
        favorite_sport = None

    return StatsOutSchema(
        total_workouts=total_workouts,
        total_minutes=total_minutes,
        total_calories=total_calories,
        favorite_sport=favorite_sport,
    )