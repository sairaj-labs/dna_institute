from uuid import UUID
from datetime import datetime

from pydantic import BaseModel

from src.genome_project.utils.enum import (
    AssessmentType,
    AssessmentStatus
)


# =========================================================
# REQUEST SCHEMA
# Used when admin creates assessment
# =========================================================

class AssessmentCreateSchema(BaseModel):

    user_id: UUID

    type: AssessmentType

    exam_date: datetime

    payment_required: bool = True


# =========================================================
# RESPONSE SCHEMA
# Returned to frontend
# =========================================================

class AssessmentResponseSchema(BaseModel):

    id: UUID

    user_id: UUID

    type: AssessmentType

    status: AssessmentStatus

    passed: bool

    exam_date: datetime

    payment_required: bool

    payment_completed: bool

    exam_unlocked: bool

    class Config:
        from_attributes = True


# =========================================================
# COMPLETE ASSESSMENT RESPONSE
# Used after diplomate conversion
# =========================================================

class AssessmentCompleteResponseSchema(BaseModel):

    message: str

    assessment_id: UUID

    user_id: UUID

    passed: bool

    diplomate_role_assigned: bool

    cycle_created: bool