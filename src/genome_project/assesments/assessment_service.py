from fastapi import HTTPException

from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from src.genome_project.assesments.assessment_repo import (
    AssessmentRepository
)

from src.genome_project.assesments.assessment_schema import (
    AssessmentCreateSchema
)

from src.genome_project.users.user_repo import UserRepository

from src.genome_project.roles.role_repo import RoleRepository

from src.genome_project.user_roles.user_role_repo import (
    UserRoleRepository
)

from src.genome_project.cycles.cycle_service import (
    CycleService
)

from src.genome_project.loggers.singleton_logger import (
    SingletonLogger
)


logger = SingletonLogger()


class AssessmentService:

    # =====================================================
    # CREATE ASSESSMENT
    #
    # ADMIN CREATES:
    # - assessment
    # - exam schedule
    # - payment setup
    # =====================================================

    @staticmethod
    def create_assessment(
        db: Session,
        payload: AssessmentCreateSchema
    ):

        try:

            # ---------------------------------------------
            # CHECK USER EXISTS
            # ---------------------------------------------

            user = UserRepository.get_user_by_id(
                db=db,
                user_id=payload.user_id
            )

            if not user:

                raise HTTPException(
                    status_code=404,
                    detail="User not found"
                )

            # ---------------------------------------------
            # CREATE ASSESSMENT
            # ---------------------------------------------

            assessment = AssessmentRepository.create_assessment(
                db=db,

                user_id=payload.user_id,

                assessment_type=payload.type,

                exam_date=payload.exam_date,


                payment_required=payload.payment_required
            )

            logger.info(
                f"Assessment created for user: {user.email}"
            )

            return assessment

        except SQLAlchemyError as e:

            logger.error(
                f"Database error while creating assessment: {str(e)}"
            )

            raise HTTPException(
                status_code=500,
                detail="Database error while creating assessment"
            )

    # =====================================================
    # UNLOCK EXAM
    #
    # ADMIN/SYSTEM ACTION
    # =====================================================

    @staticmethod
    def unlock_exam(
        db: Session,
        assessment_id
    ):

        try:

            # ---------------------------------------------
            # FETCH ASSESSMENT
            # ---------------------------------------------

            assessment = AssessmentRepository.get_assessment_by_id(
                db=db,
                assessment_id=assessment_id
            )

            if not assessment:

                raise HTTPException(
                    status_code=404,
                    detail="Assessment not found"
                )

            # ---------------------------------------------
            # CHECK PAYMENT FIRST
            # ---------------------------------------------

            if not assessment.payment_completed:

                raise HTTPException(
                    status_code=400,
                    detail="Payment not completed"
                )

            # ---------------------------------------------
            # CHECK ALREADY UNLOCKED
            # ---------------------------------------------

            if assessment.exam_unlocked:

                raise HTTPException(
                    status_code=400,
                    detail="Exam already unlocked"
                )

            # ---------------------------------------------
            # UNLOCK EXAM
            # ---------------------------------------------

            assessment = AssessmentRepository.unlock_exam(
                db=db,
                assessment=assessment
            )

            logger.info(
                f"Exam unlocked for assessment: {assessment.id}"
            )

            return {
                "message": "Exam unlocked successfully",
                "assessment_id": assessment.id,
                "exam_unlocked": assessment.exam_unlocked
            }

        except SQLAlchemyError as e:

            logger.error(
                f"Database error while unlocking exam: {str(e)}"
            )

            raise HTTPException(
                status_code=500,
                detail="Database error while unlocking exam"
            )

    # =====================================================
    # COMPLETE ASSESSMENT
    #
    # FLOW:
    #
    # Candidate Pays
    #        ↓
    # Exam Unlocks
    #        ↓
    # Candidate Completes Assessment
    #        ↓
    # Assign DIPLOMATE Role
    #        ↓
    # Create Cycle 1
    # =====================================================

    @staticmethod
    def complete_assessment(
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
            # ---------------------------------------------

            if assessment.user_id != current_user.id:

                raise HTTPException(
                    status_code=403,
                    detail="Not authorized to complete this assessment"
                )

            # ---------------------------------------------
            # CHECK ALREADY COMPLETED
            # ---------------------------------------------

            if assessment.status == "COMPLETED":

                raise HTTPException(
                    status_code=400,
                    detail="Assessment already completed"
                )

            # ---------------------------------------------
            # CHECK PAYMENT COMPLETED
            # ---------------------------------------------

            if not assessment.payment_completed:

                raise HTTPException(
                    status_code=400,
                    detail="Please complete payment first"
                )

            # ---------------------------------------------
            # CHECK EXAM UNLOCKED
            # ---------------------------------------------

            if not assessment.exam_unlocked:

                raise HTTPException(
                    status_code=400,
                    detail="Exam is not unlocked yet"
                )

            # ---------------------------------------------
            # COMPLETE ASSESSMENT
            # ---------------------------------------------

            assessment = AssessmentRepository.complete_assessment(
                db=db,
                assessment=assessment
            )

            # ---------------------------------------------
            # FETCH DIPLOMATE ROLE
            # ---------------------------------------------

            diplomate_role = RoleRepository.get_role_by_name(
                db=db,
                role_name="DIPLOMATE"
            )

            if not diplomate_role:

                raise HTTPException(
                    status_code=404,
                    detail="Diplomate role not found"
                )

            # ---------------------------------------------
            # CHECK EXISTING ROLE
            # ---------------------------------------------

            existing_role = UserRoleRepository.get_user_role(
                db=db,
                user_id=assessment.user_id,
                role_id=diplomate_role.id
            )

            diplomate_assigned = False

            # ---------------------------------------------
            # ASSIGN ROLE
            # ---------------------------------------------

            if not existing_role:

                UserRoleRepository.assign_role(
                    db=db,
                    user_id=assessment.user_id,
                    role_id=diplomate_role.id
                )

                diplomate_assigned = True

            # ---------------------------------------------
            # CREATE FIRST CYCLE
            # ---------------------------------------------

            CycleService.create_first_cycle(
                db=db,
                user_id=assessment.user_id
            )

            logger.info(
                f"Assessment completed successfully for user: {assessment.user_id}"
            )

            return {

                "message": "Assessment completed successfully",

                "assessment_id": assessment.id,

                "user_id": assessment.user_id,

                "passed": assessment.passed,

                "diplomate_role_assigned": diplomate_assigned,

                "cycle_created": True
            }

        except SQLAlchemyError as e:

            logger.error(
                f"Database error while completing assessment: {str(e)}"
            )

            raise HTTPException(
                status_code=500,
                detail="Database error while completing assessment"
            )

    # =====================================================
    # GET ALL USER ASSESSMENTS
    # =====================================================

    @staticmethod
    def get_user_assessments(
        db: Session,
        user_id
    ):
        try:
            assesments=AssessmentRepository.get_user_assessments(
                db=db,
                user_id=user_id
            )

            if not assesments:

                raise HTTPException(
                    status_code=404,
                    detail="No assessments found for this user"
                )
            return assesments
        except SQLAlchemyError as e:
            logger.error(
                f"Database error while fetching user assessments: {str(e)}"
            )
            raise HTTPException(
                status_code=500,
                detail="Database error while fetching user assessments"
            )