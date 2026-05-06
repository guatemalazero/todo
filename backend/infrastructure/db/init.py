import asyncio
from sqlalchemy.ext.asyncio import create_async_engine

import infrastructure.db.models
from infrastructure.db.base import Base

engine = create_async_engine(
    "postgresql+asyncpg://postgres:Gareefac123@localhost:5432/webhook_hub_database",
    echo=True,
)


async def create_tables():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


if __name__ == "__main__":
    asyncio.run(create_tables())