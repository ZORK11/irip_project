from pydantic import BaseModel, Field, ConfigDict
from datetime import datetime

class EventSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    event_title: str
    event_description: str
    start_at: datetime
    end_at: datetime
    location: str = Field(default=None)


class EventResponce(BaseModel):
    title: str
    description: str
    start_at: datetime
    end_at: datetime
    location: str
    capacity: int
    taken_seats: int
    registration_open: bool
    created_at: datetime

class UserSchema(BaseModel):
    pass

