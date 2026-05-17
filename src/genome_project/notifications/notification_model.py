from sqlalchemy import Column, String, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.postgresql import UUID

from src.genome_project.db.base import Base
from src.genome_project.mixins.timestamp_mixin import TimestampMixin
from src.genome_project.mixins.uuid_mixin import UUIDMixin

class Notification(Base, TimestampMixin, UUIDMixin):
    __tablename__ = "notifications"

    user_id = Column(
        UUID(as_uuid=True),
        ForeignKey("users.id"),
        nullable=False
    )

    title = Column(String, nullable=False)

    message = Column(String, nullable=False)

    is_read = Column(Boolean, default=False)

    user = relationship("User", back_populates="notifications")