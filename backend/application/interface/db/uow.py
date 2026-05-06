from typing import Protocol

from application.interface.db.repos.task import TasksRepoInterface

class UnitOfWorkInterface(Protocol):
    tasks: TasksRepoInterface

    async def commit(self) -> None: ...