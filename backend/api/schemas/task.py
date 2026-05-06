from typing import Optional
from pydantic import BaseModel
from domain.enums import TaskStatus

class TaskSchema(BaseModel):
    name: str

class TaskUpdateSchema(BaseModel):
    name: Optional[str] = None
    status: Optional[TaskStatus] = None