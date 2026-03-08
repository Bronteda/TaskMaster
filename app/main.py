# run the application with uv run python -m app.main

from fastapi import FastAPI
from .routers import tasks
# where you define route paths
app = FastAPI()
app.include_router(tasks.router, prefix="/tasks")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", reload=True)
