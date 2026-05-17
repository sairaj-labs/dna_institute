from uuid import UUID
from datetime import datetime

from pydantic import BaseModel

from src.genome_project.utils.enum import (
    MOCStatus
)


# =====================================================
# CYCLE RESPONSE
# =====================================================

class CycleResponseSchema(BaseModel):

    id: UUID

    user_id: UUID

    cycle_number: int

    start_date: datetime

    end_date: datetime

    buffer_end_date: datetime

    final_status: MOCStatus

    is_completed: bool

    class Config:
        from_attributes = True