from sqlalchemy.orm import Session
from fastapi import HTTPException, status

from src.genome_project.users.user_repo import UserRepository
from src.genome_project.users.user_schema import UserCreateSchema

from src.genome_project.user_roles.user_role_repo import UserRoleRepository
from src.genome_project.roles.role_repo import RoleRepository

from src.genome_project.utils.password_handler import hash_password


class UserService:

    @staticmethod
    def register_user(
        db: Session,
        payload: UserCreateSchema,
        certificate_url: str = None
    ):

        existing_user = UserRepository.get_user_by_email(
            db=db,
            email=payload.email
        )

        if existing_user:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email already exists"
            )

        hashed_password = hash_password(payload.password)

        user = UserRepository.create_user(
            db=db,
            first_name=payload.first_name,
            last_name=payload.last_name,
            email=payload.email,
            password=hashed_password,
            degree=payload.degree,
            title=payload.title,
            passing_year=payload.passing_year,
            degree_certificate_url=certificate_url
        )

        candidate_role = RoleRepository.get_role_by_name(
            db=db,
            role_name="CANDIDATE"
        )

        UserRoleRepository.assign_role(
            db=db,
            user_id=user.id,
            role_id=candidate_role.id
        )

            
        return user

    @staticmethod
    def get_user_profile(
        db: Session,
        user_id
    ):

        user = UserRepository.get_user_by_id(
            db=db,
            user_id=user_id
        )

        if not user:

            raise HTTPException(
                status_code=404,
                detail="User not found"
            )

        user_roles = [
            user_role.role.name
            for user_role in user.roles
            if user_role.role
        ]

        latest_role = None

        if "DIPLOMATE" in user_roles:

            latest_role = "DIPLOMATE"

        elif "CANDIDATE" in user_roles:

            latest_role = "CANDIDATE"

        return {

            "id": user.id,

            "first_name": user.first_name,

            "last_name": user.last_name,

            "email": user.email,

            "degree": user.degree,

            "title": user.title,

            "passing_year": user.passing_year,

            "degree_certificate_url": user.degree_certificate_url,

            "user_roles": latest_role
        }