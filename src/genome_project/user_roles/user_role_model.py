from sqlalchemy import Column, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.postgresql import UUID

from src.genome_project.db.base import Base
from src.genome_project.mixins.timestamp_mixin import TimestampMixin
from src.genome_project.mixins.uuid_mixin import UUIDMixin


class UserRole(Base, TimestampMixin, UUIDMixin):
    __tablename__ = "user_roles"

    user_id = Column(
        UUID(as_uuid=True),
        ForeignKey("users.id"),
        nullable=False
    )

    role_id = Column(
        UUID(as_uuid=True),
        ForeignKey("roles.id"),
        nullable=False
    )

    user = relationship(
        "User",
        back_populates="roles"
    )

    role = relationship(
        "Role",
        back_populates="users"
    )