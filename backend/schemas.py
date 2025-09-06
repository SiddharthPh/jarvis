from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class EventBase(BaseModel):
    title: str
    start_time: datetime
    end_time: Optional[datetime] = None
    notes: Optional[str] = None

class EventCreate(EventBase):
    pass

class EventOut(EventBase):
    id: int
    class Config:
        orm_mode = True
