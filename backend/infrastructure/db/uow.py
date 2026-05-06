from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker

from infrastructure.db.repos.task import TaskRepo

class UnitOfWork:
    def __init__(
        self,
        session_factory: async_sessionmaker[AsyncSession]
    ):
        self._session_factory = session_factory

        self.tasks = None

        self._async_session = None



    async def __aenter__(self) -> 'UnitOfWork':
        self._async_session = self._session_factory()

        self.tasks = TaskRepo(self._async_session)

        return self

    async def __aexit__(self, exc_type, exc, tb):
        try:
            if exc_type:
                await self._async_session.rollback()

                return False
        finally:
            await self._async_session.close()
        

    async def commit(self) -> None:
       await self._async_session.commit()