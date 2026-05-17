from sqlalchemy import (
    Column,
    Enum,
    Boolean,
    ForeignKey,
    String,
    DateTime
)

from sqlalchemy.orm import relationship

from sqlalchemy.dialects.postgresql import UUID

from src.genome_project.utils.enum import (
    AssessmentType,
    AssessmentStatus
)

from src.genome_project.db.base import Base

from src.genome_project.mixins.timestamp_mixin import (
    TimestampMixin
)

from src.genome_project.mixins.uuid_mixin import (
    UUIDMixin
)


class Assessment(Base, TimestampMixin, UUIDMixin):

    __tablename__ = "assessments"

    # =====================================================
    # USER LINK
    # =====================================================

    user_id = Column(
        UUID(as_uuid=True),
        ForeignKey("users.id"),
        nullable=False
    )

    # =====================================================
    # ASSESSMENT DETAILS
    # =====================================================

    type = Column(
        Enum(AssessmentType),
        nullable=False
    )

    status = Column(
        Enum(AssessmentStatus),
        default=AssessmentStatus.PENDING
    )

    passed = Column(
        Boolean,
        default=False
    )

    # =====================================================
    # EXAM DETAILS
    # =====================================================

    exam_date = Column(
        DateTime,
        nullable=True
    )

    # =====================================================
    # PAYMENT & EXAM FLOW
    # =====================================================

    payment_required = Column(
        Boolean,
        default=True
    )

    payment_completed = Column(
        Boolean,
        default=False
    )

    exam_unlocked = Column(
        Boolean,
        default=False
    )

    # =====================================================
    # RELATIONSHIPS
    # =====================================================

    user = relationship(
        "User",
        back_populates="assessments"
    )