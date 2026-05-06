from typing import Annotated
from datetime import datetime
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import DateTime, Enum

from infrastructure.services.func import FuncService
from infrastructure.db.base import Base
from domain.enums import TaskStatus

pk = Annotated[str, mapped_column(primary_key=True, default=FuncService.generate_pk)]

class Task(Base):
    __tablename__ = 'new_test_cool_model'

    id: Mapped[pk]
    name: Mapped[str] = mapped_column(nullable=False)
    status: Mapped[TaskStatus] = mapped_column(Enum(TaskStatus, native_enum = False), nullable=False, default=TaskStatus.IN_WAIT)

    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=False), default=datetime.now)