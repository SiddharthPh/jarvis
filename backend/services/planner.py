from sqlalchemy.orm import Session
from .gpt import get_strategy
from ..crud import get_events_today

def generate_strategy(db: Session, user_id: int, context_message: str = None):
    events = get_events_today(db, user_id)
    return get_strategy(events, context_message)
