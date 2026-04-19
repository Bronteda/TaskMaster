

from typing import Optional

from pydantic import BaseModel


class TaskCreate(BaseModel):
    title: str


class TaskUpdate(BaseModel):
    title: Optional[str] = None


class TaskResponse(BaseModel):
    id: int
    title: str

    class Config:
        orm_mode = True
