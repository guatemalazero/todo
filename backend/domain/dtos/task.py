from typing import Optional
from dataclasses import dataclass

from domain.dtos._base import BaseDataclass
from domain.enums import TaskStatus

@dataclass(frozen=True)
class TaskCreationDTO(BaseDataclass):
    name: str
    text: str

@dataclass(frozen=True)
class TaskDTO(BaseDataclass):
    id: str
    name: str
    status: TaskStatus
    created_at: str

@dataclass(frozen=True)
class TaskFilterDTO(BaseDataclass):
    id: Optional[str] = None
    name: Optional[str] = None
    text: Optional[str] = None
    created_at: Optional[str] = None