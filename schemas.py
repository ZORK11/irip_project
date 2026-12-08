from pydantic import BaseModel, Field, ConfigDict
from datetime import datetime

class EventSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    event_title: str
    event_description: str
    start_at: datetime
    end_at: datetime
    location: str = Field(default=None)


class EventResponse(BaseModel):
    id: int
    model_config = ConfigDict(from_attributes=True)
    title: str
    description: str
    start_at: datetime
    end_at: datetime
    location: str
    capacity: int
    taken_seats: int
    registration_open: bool
    organizer_id: int
    category_id: int
    created_at: datetime


class EventCreate(BaseModel):
    title: str = Field(..., min_length=3, max_length=255)
    description: str | None = None
    start_at: datetime
    end_at: datetime
    location: str | None = None
    capacity: int = Field(..., gt=0, le=10_000)
    category_id: int | None = None
    registration_open: bool = True

