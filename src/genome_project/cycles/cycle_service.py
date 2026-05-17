from datetime import datetime
from dateutil.relativedelta import relativedelta

from fastapi import HTTPException

from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from src.genome_project.cycles.cycle_repo import (
    CycleRepository
)

from src.genome_project.utils.enum import (
    MOCStatus
)

from src.genome_project.loggers.singleton_logger import (
    SingletonLogger
)


logger = SingletonLogger()


class CycleService:

    # =====================================================
    # CREATE FIRST CERTIFICATION CYCLE
    #
    # Triggered after assessment completion
    #
    # RULE:
    # 3 Year Active Cycle
    # + 1 Year Buffer
    # =====================================================

    @staticmethod
    def create_first_cycle(
        db: Session,
        user_id
    ):

        try:

            # ---------------------------------------------
            # CHECK USER ALREADY HAS CYCLE
            # Prevent duplicate cycle creation
            # ---------------------------------------------

            existing_cycle = CycleRepository.get_latest_cycle(
                db=db,
                user_id=user_id
            )

            if existing_cycle:

                raise HTTPException(
                    status_code=400,
                    detail="User already has a cycle"
                )

            # ---------------------------------------------
            # CREATE DATES
            # ---------------------------------------------

            start_date = datetime.utcnow()

            # ---------------------------------------------
            # MAIN 3 YEAR PERIOD
            # ---------------------------------------------

            end_date = start_date + relativedelta(
                years=3
            )

            # ---------------------------------------------
            # 1 YEAR BUFFER
            # ---------------------------------------------

            buffer_end_date = end_date + relativedelta(
                years=1
            )

            # ---------------------------------------------
            # CREATE CYCLE 1
            # ---------------------------------------------

            cycle = CycleRepository.create_cycle(
                db=db,
                user_id=user_id,
                cycle_number=1,
                start_date=start_date,
                end_date=end_date,
                buffer_end_date=buffer_end_date
            )

            logger.info(
                f"Cycle 1 created for user: {user_id}"
            )

            return cycle

        except SQLAlchemyError as e:

            logger.error(
                f"Database error while creating cycle: {str(e)}"
            )

            raise HTTPException(
                status_code=500,
                detail="Database error while creating cycle"
            )

    # =====================================================
    # CREATE NEXT CYCLE
    #
    # Cycle 1 -> Cycle 2
    # Cycle 2 -> Cycle 3
    # =====================================================

    @staticmethod
    def create_next_cycle(
        db: Session,
        user_id
    ):

        try:

            # ---------------------------------------------
            # FETCH LATEST CYCLE
            # ---------------------------------------------

            latest_cycle = CycleRepository.get_latest_cycle(
                db=db,
                user_id=user_id
            )

            if not latest_cycle:

                raise HTTPException(
                    status_code=404,
                    detail="No previous cycle found"
                )

            # ---------------------------------------------
            # LIMIT TO 3 CYCLES
            # ---------------------------------------------

            if latest_cycle.cycle_number >= 3:

                raise HTTPException(
                    status_code=400,
                    detail="Maximum cycles reached"
                )

            # ---------------------------------------------
            # NEW CYCLE STARTS AFTER PREVIOUS BUFFER
            # ---------------------------------------------

            start_date = latest_cycle.buffer_end_date

            end_date = start_date + relativedelta(
                years=3
            )

            buffer_end_date = end_date + relativedelta(
                years=1
            )

            # ---------------------------------------------
            # CREATE NEXT CYCLE
            # ---------------------------------------------

            cycle = CycleRepository.create_cycle(
                db=db,
                user_id=user_id,
                cycle_number=latest_cycle.cycle_number + 1,
                start_date=start_date,
                end_date=end_date,
                buffer_end_date=buffer_end_date
            )

            logger.info(
                f"Cycle {cycle.cycle_number} created for user: {user_id}"
            )

            return cycle

        except SQLAlchemyError as e:

            logger.error(
                f"Database error while creating next cycle: {str(e)}"
            )

            raise HTTPException(
                status_code=500,
                detail="Database error while creating next cycle"
            )