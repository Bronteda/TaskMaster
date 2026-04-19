# run the application with uv run python -m app.main

from fastapi import FastAPI, Depends
from .database import SessionLocal, engine, Base
from sqlalchemy.orm import Session
from .routers import tasks_db
# where you define route paths
app = FastAPI()
Base.metadata.create_all(bind=engine)

app.include_router(tasks_db.router, prefix="/tasks")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", reload=True)
