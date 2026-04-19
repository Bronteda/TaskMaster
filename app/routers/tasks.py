from typing import Any, Dict, List

from fastapi import APIRouter, HTTPException, Request

from app.schemas.task import TaskCreate, TaskUpdate
# your routes
router = APIRouter()

tasks: List[Dict[str, Any]] = [
    {
        "id": 1,
        "title": "buy milk"
    },
    {
        "id": 2,
        "title": "buy butter"
    }
]


@router.get("/")
async def list_tasks():
    return tasks


@router.get("/{task_id}", status_code=200)
async def get_task(task_id: int):
    try:
        found_task = {}
        for task in tasks:
            if task.get("id") == task_id:
                return task
            else:
                found_task = None

        if found_task == None:
            raise HTTPException(status_code=404, detail="task not found")

        return found_task
    except Exception as e:
        raise HTTPException(
            status_code=500, detail="internal error finding task")


@router.post("/", status_code=202)
async def add_task(task: TaskCreate):
    try:
        new_task = {
            "id": len(tasks)+1,
            "title": task.title
        }
        tasks.append(new_task)

        # return new_task
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal error {e}")


@router.put("/{task_id}", status_code=201)
async def update_task(task_id: int, task: TaskUpdate):
    try:
        for t in tasks:
            if t.get("id") == task_id:
                t["title"] = task.title
                return t
        raise HTTPException(status_code=404, detail="Task not found")
    except Exception as e:
        raise HTTPException(
            status_code=500, detail="Internal Error updating full task")

@router.delete("/{task_id}")
async def delete_task(task_id: int):
    try:
        global tasks
        original_length = len(tasks)
        tasks = [t for t in tasks if t.get("id") != task_id]
        if len(tasks) == original_length:
            raise HTTPException(status_code=404, detail="Task not found")
        return {"message": "Task deleted"}
    except Exception as e:
        raise HTTPException(
            status_code=500, detail="Internal Error Delete a task")
