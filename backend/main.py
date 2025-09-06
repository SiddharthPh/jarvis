from fastapi import FastAPI
from .routers import advice,events

app = FastAPI()
app.include_router(advice.router)
app.include_router(events.router)