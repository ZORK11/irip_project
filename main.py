from fastapi import FastAPI, Depends, Query
from fastapi.middleware.cors import CORSMiddleware
from database import engine, Base, get_db, Session
from models import *
from auth import router as auth_router  # Импортируем твой роутер из auth.py
from schemas import EventSchema, UserSchema, EventResponce
from models import Event, Category
from typing import List
from datetime import datetime

Base.metadata.create_all(bind=engine)

# 1. Создаем приложение (вот тут появляется app!)
app = FastAPI(title="ИРИП МИРЭА API", version="1.0.0")

# 2. Настраиваем CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 3. Подключаем роутер (логин)
app.include_router(auth_router)

@app.get("/events", response_model=List[EventResponce])
def get_events(from_: datetime = Query(..., alias="from"),
               to: datetime = Query(..., alias="to"),
               db: Session = Depends(get_db)):

    events = db.query(Event).filter(Event.start_at >= from_, Event.start_at <= to, Event.registration_open).all()
    return events
