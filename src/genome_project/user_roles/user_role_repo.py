from uuid import UUID

from sqlalchemy.orm import Session

from src.genome_project.user_roles.user_role_model import (
    UserRole
)


class UserRoleRepository:

    # =====================================================
    # ASSIGN ROLE TO USER
    # =====================================================

    @staticmethod
    def assign_role(
        db: Session,
        user_id: UUID,
        role_id: UUID
    ):

        user_role = UserRole(
            user_id=user_id,
            role_id=role_id
        )

        db.add(user_role)

        db.commit()

        db.refresh(user_role)

        return user_role

    # =====================================================
    # GET ALL USER ROLES
    # =====================================================

    @staticmethod
    def get_user_roles(
        db: Session,
        user_id: UUID
    ):

        return (
            db.query(UserRole)
            .filter(UserRole.user_id == user_id)
            .all()
        )

    # =====================================================
    # GET SPECIFIC USER ROLE
    # =====================================================

    @staticmethod
    def get_user_role(
        db: Session,
        user_id: UUID,
        role_id: UUID
    ):

        return (
            db.query(UserRole)
            .filter(
                UserRole.user_id == user_id,
                UserRole.role_id == role_id
            )
            .first()
        )
