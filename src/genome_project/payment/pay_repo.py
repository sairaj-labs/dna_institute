from sqlalchemy.orm import Session
from src.genome_project.assesments.assessment_model import Assessment
from uuid import UUID
# =====================================================
# COMPLETE PAYMENT
# =====================================================

@staticmethod
def complete_payment(
    db: Session,
    assessment: Assessment
):

    assessment.payment_completed = True

    # ---------------------------------------------
    # Unlock exam automatically after payment
    # ---------------------------------------------

    assessment.exam_unlocked = True

    db.commit()

    db.refresh(assessment)

    return assessment

