from sqlalchemy.orm import Session

from src.genome_project.cycles.cycle_model import (
    CertificationCycle
)


class CycleRepository:

    # =====================================================
    # CREATE NEW CYCLE
    # =====================================================

    @staticmethod
    def create_cycle(
        db: Session,
        user_id,
        cycle_number,
        start_date,
        end_date,
        buffer_end_date
    ):

        cycle = CertificationCycle(

            user_id=user_id,

            cycle_number=cycle_number,

            start_date=start_date,

            end_date=end_date,

            buffer_end_date=buffer_end_date
        )

        db.add(cycle)

        db.commit()

        db.refresh(cycle)

        return cycle

    # =====================================================
    # GET USER CYCLES
    # =====================================================

    @staticmethod
    def get_user_cycles(
        db: Session,
        user_id
    ):

        return (
            db.query(CertificationCycle)
            .filter(
                CertificationCycle.user_id == user_id
            )
            .all()
        )

    # =====================================================
    # GET LATEST USER CYCLE
    # =====================================================

    @staticmethod
    def get_latest_cycle(
        db: Session,
        user_id
    ):

        return (
            db.query(CertificationCycle)
            .filter(
                CertificationCycle.user_id == user_id
            )
            .order_by(
                CertificationCycle.cycle_number.desc()
            )
            .first()
        )