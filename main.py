from fastapi import FastAPI
from mysite.api.auth import auth_router
from mysite.api.workouts import workout_router
from database.db import engine
from database.models import Base
import uvicorn

Base.metadata.create_all(bind=engine)

sport_app = FastAPI(title='Sport Tracker')

sport_app.include_router(auth_router)
sport_app.include_router(workout_router)

if __name__ == '__main__':
    uvicorn.run(sport_app, host='127.0.0.1', port=8003)