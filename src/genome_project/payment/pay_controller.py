from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from src.genome_project.db.session import get_db
from src.genome_project.payment.pay_service import PaymentService
from src.genome_project.payment.pay_schema import PaymentResponseSchema
from src.genome_project.auth.auth_dependency import get_current_user

router = APIRouter(
    prefix="/assessments",
    tags=["Assessments"]
)


# =====================================================
# CANDIDATE COMPLETES PAYMENT
# =====================================================

@router.put(
    "/pay",
    response_model=PaymentResponseSchema
)
def complete_payment(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):

    return PaymentService.complete_payment(
        db=db,
        current_user=current_user
    )