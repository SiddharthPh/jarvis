from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..db import SessionLocal
from ..services.planner import generate_strategy

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/advice")
def get_advice(user_id: int, context: str = None, db: Session = Depends(get_db)):
    strategy = generate_strategy(db, user_id, context)
    return {"strategy": strategy}
