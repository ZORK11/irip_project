from fastapi import FastAPI, Depends, Query, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.sql.functions import current_user
from database import engine, Base, get_db, Session
from models import *
from auth import router as auth_router
from schemas import EventCreate, EventResponse
from models import Event, Category
from typing import List
from datetime import datetime
from security import get_current_user

Base.metadata.create_all(bind=engine)

app = FastAPI(title="ИРИП МИРЭА API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router)


@app.get("/api/events", response_model=List[EventResponse])
def get_events(from_: datetime = Query(..., alias="from"),
               to: datetime = Query(..., alias="to"),
               db: Session = Depends(get_db)):
    events = db.query(Event).filter(Event.start_at >= from_, Event.start_at <= to, Event.registration_open).order_by(
        Event.start_at.asc()).all()
    return events


@app.post('/api/createEvent', response_model=EventResponse)
def create_event(payload: EventCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    event = Event(**payload.model_dump(), organizer_id=current_user.id, taken_seats=0)
    db.add(event)
    db.commit()
    db.refresh(event)
    return event


@app.get('/api/events/{event_id}', response_model=EventResponse)
def get_event_by_id(event_id: int, db: Session = Depends(get_db)):
    event = db.query(Event).filter(Event.id == event_id).first()
    if event is None:
        raise HTTPException(status_code=404, detail='Event not found')
    return event


