from sqlalchemy import Column, String, Integer, Boolean, Enum
from sqlalchemy.orm import relationship

from src.genome_project.db.base import Base
from src.genome_project.mixins.timestamp_mixin import TimestampMixin
from src.genome_project.mixins.uuid_mixin import UUIDMixin
from sqlalchemy import Column, String, Integer, Boolean
from sqlalchemy.orm import relationship


class User(Base, TimestampMixin, UUIDMixin):
    __tablename__ = "users"

    first_name = Column(String, nullable=False)

    last_name = Column(String, nullable=False)

    email = Column(String, unique=True, nullable=False)

    password = Column(String, nullable=False)

    degree = Column(String, nullable=False)

    title = Column(String, nullable=False)

    passing_year = Column(Integer, nullable=False)

    degree_certificate_url = Column(String, nullable=True)

    certification_lost = Column(Boolean, default=False)

    roles = relationship(
        "UserRole",
        back_populates="user"
    )

    assessments = relationship(
        "Assessment",
        back_populates="user"
    )

    cycles = relationship(
        "CertificationCycle",
        back_populates="user"
    )