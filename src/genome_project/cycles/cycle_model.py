from sqlalchemy import Column, Integer, DateTime, Boolean, Enum, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.postgresql import UUID

from src.genome_project.db.base import Base
from src.genome_project.mixins.timestamp_mixin import TimestampMixin
from src.genome_project.mixins.uuid_mixin import UUIDMixin
from src.genome_project.utils.enum import MOCStatus


class CertificationCycle(Base, TimestampMixin, UUIDMixin):
    __tablename__ = "certification_cycles"

    user_id = Column(
        UUID(as_uuid=True),
        ForeignKey("users.id"),
        nullable=False
    )

    cycle_number = Column(Integer, nullable=False)

    start_date = Column(DateTime, nullable=False)

    end_date = Column(DateTime, nullable=False)

    buffer_end_date = Column(DateTime, nullable=False)

    final_status = Column(
        Enum(MOCStatus),
        default=MOCStatus.PENDING
    )

    is_completed = Column(Boolean, default=False)

    user = relationship("User", back_populates="cycles")

    moc_tasks = relationship(
        "MOCTask",
        back_populates="cycle"
    )