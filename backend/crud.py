from sqlalchemy.orm import Session
from . import models, schemas

def get_events_today(db: Session, user_id: int):
    from datetime import datetime, timedelta
    today = datetime.now().date()
    tomorrow = today + timedelta(days=1)
    return db.query(models.Event).filter(
        models.Event.user_id == user_id,
        models.Event.start_time >= today,
        models.Event.start_time < tomorrow
    ).all()

def create_event(db: Session, user_id: int, event: schemas.EventCreate):
    db_event = models.Event(**event.dict(), user_id=user_id)
    db.add(db_event)
    db.commit()
    db.refresh(db_event)
    return db_event

def update_event_time(db: Session, event_id: int, new_start):
    event = db.query(models.Event).filter(models.Event.id == event_id).first()
    if event:
        event.start_time = new_start
        db.commit()
        db.refresh(event)
    return event
