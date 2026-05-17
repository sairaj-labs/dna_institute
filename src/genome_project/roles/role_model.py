from sqlalchemy import Column, String
from sqlalchemy.orm import relationship
from src.genome_project.db.base import Base
from src.genome_project.mixins.timestamp_mixin import TimestampMixin
from src.genome_project.mixins.uuid_mixin import UUIDMixin


class Role(Base, TimestampMixin, UUIDMixin):
    __tablename__ = "roles"

    name = Column(String, unique=True, nullable=False)

    users = relationship(
        "UserRole",
        back_populates="role"
    )