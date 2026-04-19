from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db
from model.task import Task
from schemas.task import TaskCreate, TaskResponse

router = APIRouter()


@router.post("/", response_model=TaskResponse)
def create_task(task: TaskCreate, db: Session = Depends(get_db)):
    db_task = Task(title=task.title)
    db.add(db_task)
    db.commit()
    db.refresh(db_task)
    return db_task
