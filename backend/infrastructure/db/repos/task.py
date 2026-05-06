from typing import Optional, Any
from sqlalchemy import select, update, delete
from sqlalchemy.ext.asyncio import AsyncSession

from infrastructure.db.models import Task
from domain.dtos.task import (
    TaskCreationDTO,
    TaskDTO
)


class TaskRepo:
    def __init__(
        self,
        async_session: AsyncSession
    ):
        self._async_session = async_session

    async def create_task(self, data: dict[str, Any]) -> str:

        task = Task(**data)

        self._async_session.add(task)
        await self._async_session.flush()

        return task.id

    async def read_task(self, filters: dict[str, Any]) -> Optional[TaskDTO]:
        print(filters, 'filters')
        query = select(Task).filter_by(**filters)

        q_result = await self._async_session.execute(query)
        task = q_result.scalar_one_or_none()

        if task is None:
            return None
        
        dto = TaskDTO(
            id = task.id,
            name = task.name,
            text = task.text,
            created_at = task.created_at
        )

        return dto
    
    async def update_task(self, id: str, values: dict[str, Any]) -> None :
        statement = update(Task).where(
            Task.id == id
        ).values(**values)

        await self._async_session.execute(statement)

    async def delete_task(self, id: str) -> None:
        statement = delete(Task).where(Task.id == id)

        await self._async_session.execute(statement)


    async def read_tasks(self, filters: dict[str, Any]) -> Optional[list[TaskDTO]]:
        query = select(Task).filter_by(**filters)

        q_result = await self._async_session.execute(query)
        tasks = q_result.scalars()

        if tasks is None:
            return None
        
        result: list[TaskDTO] = []
        for task in tasks:
            result.append(
                TaskDTO(
                    id = task.id,
                    name = task.name,
                    status=task.status,
                    created_at=task.created_at
                )
            )

        return result