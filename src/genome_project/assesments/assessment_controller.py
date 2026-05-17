from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from src.genome_project.db.session import get_db

from src.genome_project.assesments.assessment_service import (
    AssessmentService
)

from src.genome_project.assesments.assessment_schema import (
    AssessmentCreateSchema,
    AssessmentResponseSchema,
    AssessmentCompleteResponseSchema
)

from src.genome_project.auth.auth_dependency import (
    require_roles,
    get_current_user
)


router = APIRouter(
    prefix="/assessments",
    tags=["Assessments"]
)


# =========================================================
# CREATE ASSESSMENT
# ONLY ADMIN CAN CREATE
# =========================================================

@router.post(
    "/create",
    response_model=AssessmentResponseSchema
)
def create_assessment(
    payload: AssessmentCreateSchema,
    db: Session = Depends(get_db),
    current_user=Depends(require_roles(["ADMIN"]))
):

    return AssessmentService.create_assessment(
        db=db,
        payload=payload
    )


# =========================================================
# COMPLETE ASSESSMENT
# ONLY ADMIN CAN COMPLETE
# =========================================================

@router.put(
    "/complete",
    response_model=AssessmentCompleteResponseSchema
)
def complete_assessment(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):

    return AssessmentService.complete_assessment(
        db=db,
        current_user=current_user
    )


# =========================================================
# GET USER ASSESSMENTS
# =========================================================

@router.get(
    "/user",
    response_model=list[AssessmentResponseSchema]
)
def get_user_assessments(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):

    return AssessmentService.get_user_assessments(
        db=db,
        user_id=current_user.id
    )