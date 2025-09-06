from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..db import SessionLocal
from .. import schemas, crud

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/event/add", response_model=schemas.EventOut)
def add_event(user_id: int, event: schemas.EventCreate, db: Session = Depends(get_db)):
    return crud.create_event(db, user_id, event)

@router.post("/event/reschedule", response_model=schemas.EventOut)
def reschedule_event(event_id: int, start_time: str, db: Session = Depends(get_db)):
    from datetime import datetime
    event = db.query(crud.models.Event).filter(crud.models.Event.id == event_id).first()
    if not event:
        return {"error": "Event not found"}
    event.start_time = datetime.fromisoformat(start_time)
    db.commit()
    db.refresh(event)
    return event

@router.get("/events/list")
def list_events(user_id: int, range: str = "today", status: str = None, db: Session = Depends(get_db)):
    """
    range: "today" or "week"
    status: "pending", "completed", "canceled", or None
    """
    from datetime import datetime, timedelta

    start = datetime.now().date()
    end = start + (timedelta(days=1) if range == "today" else timedelta(days=7))

    query = db.query(crud.models.Event).filter(
        crud.models.Event.user_id == user_id,
        crud.models.Event.start_time >= start,
        crud.models.Event.start_time < end
    )
    if status:
        query = query.filter(crud.models.Event.status == status)

    events = query.all()
    return [
        {
            "id": e.id,
            "title": e.title,
            "start_time": e.start_time.isoformat(),
            "status": e.status
        }
        for e in events
    ]

@router.post("/event/complete")
def complete_event(event_id: int, db: Session = Depends(get_db)):
    event = db.query(crud.models.Event).filter(crud.models.Event.id == event_id).first()
    if not event:
        return {"error": "Event not found"}
    event.status = "completed"
    db.commit()
    db.refresh(event)
    return {"id": event.id, "title": event.title, "status": event.status}