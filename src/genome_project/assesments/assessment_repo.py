from uuid import UUID

from sqlalchemy.orm import Session

from src.genome_project.assesments.assessment_model import Assessment

from src.genome_project.utils.enum import (
    AssessmentStatus
)


class AssessmentRepository:

    # =====================================================
    # CREATE NEW ASSESSMENT
    # =====================================================

    @staticmethod
    def create_assessment(
        db: Session,
        user_id: UUID,
        assessment_type,
        exam_date,
        payment_required=True
    ):

        assessment = Assessment(
            user_id=user_id,

            type=assessment_type,

            status=AssessmentStatus.PENDING,

            passed=False,

            exam_date=exam_date,

            payment_required=payment_required,

            payment_completed=False,

            exam_unlocked=False
        )

        db.add(assessment)

        db.commit()

        db.refresh(assessment)

        return assessment

    # =====================================================
    # GET ASSESSMENT BY ID
    # =====================================================

    @staticmethod
    def get_assessment_by_id(
        db: Session,
        assessment_id: UUID
    ):

        return (
            db.query(Assessment)
            .filter(Assessment.id == assessment_id)
            .first()
        )

    # =====================================================
    # GET ALL USER ASSESSMENTS
    # =====================================================

    @staticmethod
    def get_user_assessments(
        db: Session,
        user_id: UUID
    ):

        return (
            db.query(Assessment)
            .filter(Assessment.user_id == user_id)
            .all()
        )

    # =====================================================
    # UNLOCK EXAM
    # =====================================================

    @staticmethod
    def unlock_exam(
        db: Session,
        assessment
    ):

        assessment.exam_unlocked = True

        db.commit()

        db.refresh(assessment)

        return assessment

    # =====================================================
    # MARK ASSESSMENT COMPLETED
    # =====================================================

    @staticmethod
    def complete_assessment(
        db: Session,
        assessment
    ):

        assessment.status = AssessmentStatus.COMPLETED

        assessment.passed = True

        db.commit()

        db.refresh(assessment)

        return assessment
    
    @staticmethod
    def get_pending_assessment_by_user(
        db: Session,
        user_id: UUID
    ):

        return (
            db.query(Assessment)
            .filter(
                Assessment.user_id == user_id,
                Assessment.status == AssessmentStatus.PENDING
            )
            .order_by(Assessment.created_at.desc())
            .first()
        )