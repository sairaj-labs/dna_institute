from sqlalchemy import Column, Boolean, DateTime, Enum, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.postgresql import UUID

from src.genome_project.db.base import Base
from src.genome_project.mixins.timestamp_mixin import TimestampMixin
from src.genome_project.mixins.uuid_mixin import UUIDMixin
from src.genome_project.utils.enum import MOCStatus, MOCTaskType


class MOCTask(Base, TimestampMixin, UUIDMixin):
    __tablename__ = "moc_tasks"

    cycle_id = Column(
        UUID(as_uuid=True),
        ForeignKey("certification_cycles.id"),
        nullable=False
    )

    task_type = Column(
        Enum(MOCTaskType),
        nullable=False
    )

    completed = Column(Boolean, default=False)

    completed_at = Column(DateTime, nullable=True)

    status = Column(
        Enum(MOCStatus),
        default=MOCStatus.PENDING
    )

    cycle = relationship(
        "CertificationCycle",
        back_populates="moc_tasks"
    )