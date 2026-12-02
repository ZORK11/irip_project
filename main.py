from fastapi import FastAPI, Depends, Query
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.sql.functions import current_user

from database import engine, Base, get_db, Session
from models import *
from auth import router as auth_router  # Импортируем твой роутер из auth.py
from schemas import EventCreate, EventResponse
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

@app.get("/events", response_model=List[EventResponse])
def get_events(from_: datetime = Query(..., alias="from"),
               to: datetime = Query(..., alias="to"),
               db: Session = Depends(get_db)):

    events = db.query(Event).filter(Event.start_at >= from_, Event.start_at <= to, Event.registration_open).order_by(Event.start_at.asc()).all()
    return events

@app.post('/createEvent', response_model=EventResponse)
def create_event(payload: EventCreate, db: Session = Depends(get_db)):
    current_user = 1
    event = Event(**payload.model_dump(),organizer_id = current_user, taken_seats = 0)
    db.add(event)
    db.commit()
    db.refresh(event)
    return event
