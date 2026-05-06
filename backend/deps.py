from typing import Annotated
from fastapi import Depends
from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine

from infrastructure.db.uow import UnitOfWork
from application.interface.db.uow import UnitOfWorkInterface

# db Синглтоны
engine = create_async_engine('postgresql+asyncpg://postgres:Gareefac123@localhost:5432/webhook_hub_database')
session_factory = async_sessionmaker(engine)

# Функции
async def get_uow():
    async with UnitOfWork(session_factory=session_factory) as uow:
        yield uow

# Annotated
uow = Annotated[UnitOfWorkInterface, Depends(get_uow)]