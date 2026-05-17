from fastapi import HTTPException

from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from src.genome_project.assesments.assessment_repo import (
    AssessmentRepository
)

from src.genome_project.loggers.singleton_logger import (
    SingletonLogger
)


logger = SingletonLogger()


class PaymentService:

    # =====================================================
    # COMPLETE PAYMENT
    #
    # FLOW:
    # Candidate Pays
    #        ↓
    # Payment Completed
    #        ↓
    # Exam Automatically Unlocks
    # =====================================================

    @staticmethod
    def complete_payment(
        db: Session,
        current_user
    ):

        try:

            # ---------------------------------------------
            # FETCH ASSESSMENT
            # ---------------------------------------------
            assessment = AssessmentRepository.get_pending_assessment_by_user(
                db=db,
                user_id=current_user.id
            )

            if not assessment:

                raise HTTPException(
                    status_code=404,
                    detail="Assessment not found"
                )

            # ---------------------------------------------
            # SECURITY CHECK
            # User can only pay for own assessment
            # ---------------------------------------------

            if assessment.user_id != current_user.id:

                raise HTTPException(
                    status_code=403,
                    detail="Not authorized"
                )

            # ---------------------------------------------
            # CHECK PAYMENT REQUIRED
            # ---------------------------------------------

            if not assessment.payment_required:

                raise HTTPException(
                    status_code=400,
                    detail="Payment is not required"
                )

            # ---------------------------------------------
            # CHECK ALREADY PAID
            # ---------------------------------------------

            if assessment.payment_completed:

                raise HTTPException(
                    status_code=400,
                    detail="Payment already completed"
                )

            # ---------------------------------------------
            # COMPLETE PAYMENT
            # ---------------------------------------------

            assessment.payment_completed = True

            # ---------------------------------------------
            # AUTO UNLOCK EXAM
            # ---------------------------------------------

            assessment.exam_unlocked = True

            db.commit()

            db.refresh(assessment)

            logger.info(
                f"Payment completed for assessment: {assessment.id}"
            )

            return {

                "message": "Payment completed successfully",

                "assessment_id": assessment.id,

                "payment_completed": assessment.payment_completed,

                "exam_unlocked": assessment.exam_unlocked
            }

        except SQLAlchemyError as e:

            logger.error(
                f"Database error during payment: {str(e)}"
            )

            raise HTTPException(
                status_code=500,
                detail="Database error during payment"
            )