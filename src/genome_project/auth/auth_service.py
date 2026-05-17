from fastapi import HTTPException, status
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from src.genome_project.users.user_repo import UserRepository
from src.genome_project.roles.role_repo import RoleRepository
from src.genome_project.user_roles.user_role_repo import UserRoleRepository

from src.genome_project.auth.auth_schema import (
    UserCreateSchema,
    UserLogin
)

from src.genome_project.utils.password_handler import (
    hash_password,
    verify_password
)

from src.genome_project.utils.jwt_handler import (
    create_access_token,
    create_refresh_token,
    decode_access_token
)

from src.genome_project.loggers.singleton_logger import SingletonLogger


logger = SingletonLogger()


class AuthService:

    @staticmethod
    def register_user(
        db: Session,
        payload: UserCreateSchema
    ):

        try:

            logger.info(
                f"Registration request received for email: {payload.email}"
            )

            existing_user = UserRepository.get_user_by_email(
                db=db,
                email=payload.email
            )

            if existing_user:

                logger.warning(
                    f"Registration failed. Email already exists: {payload.email}"
                )

                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="User with this email already exists"
                )

            hashed_password = hash_password(
                payload.password
            )

            user = UserRepository.create_user(
                db=db,
                first_name=payload.first_name,
                last_name=payload.last_name,
                email=payload.email,
                password=hashed_password,
                degree=payload.degree,
                title=payload.title,
                passing_year=payload.passing_year
            )

            candidate_role = RoleRepository.get_role_by_name(
                db=db,
                role_name="CANDIDATE"
            )

            if not candidate_role:

                raise HTTPException(
                    status_code=500,
                    detail="Candidate role not found"
                )

            user_role = UserRoleRepository.assign_role(
                db=db,
                user_id=user.id,
                role_id=candidate_role.id
            )

            logger.info(
                f"User registered successfully: {payload.email}"
            )

            return {
                "message": "User registered successfully",

                "user": {
                    "id": str(user.id),
                    "first_name": user.first_name,
                    "last_name": user.last_name,
                    "email": user.email
                },

                "role": {
                    "id": str(candidate_role.id),
                    "name": candidate_role.name
                }
            }

        except SQLAlchemyError as e:

            logger.error(
                f"Database error during registration: {str(e)}"
            )

            raise HTTPException(
                status_code=500,
                detail="Database error during registration"
            )

    @staticmethod
    def login_user(
        db: Session,
        email: str,
        password: str
    ):

        try:

            logger.info(
                f"Login attempt for email: {email}"
            )

            user = UserRepository.get_user_by_email(
                db=db,
                email=email
            )

            if not user:

                logger.warning(
                    f"Login failed. User not found: {email}"
                )

                raise HTTPException(
                    status_code=status.HTTP_401_UNAUTHORIZED,
                    detail="Invalid email or password"
                )

            password_valid = verify_password(
                password,
                user.password
            )

            if not password_valid:

                logger.warning(
                    f"Login failed. Incorrect password: {email}"
                )

                raise HTTPException(
                    status_code=status.HTTP_401_UNAUTHORIZED,
                    detail="Invalid email or password"
                )

            user_roles = UserRoleRepository.get_user_roles(
                db=db,
                user_id=user.id
            )

            if not user_roles:

                logger.warning(
                    f"No roles assigned to user: {email}"
                )

                raise HTTPException(
                    status_code=status.HTTP_403_FORBIDDEN,
                    detail="No roles assigned"
                )

            roles = [
                user_role.role.name
                for user_role in user_roles
            ]

            access_token = create_access_token({
                "sub": str(user.id),
                "roles": roles
            })

            refresh_token = create_refresh_token({
                "sub": str(user.id)
            })

            logger.info(
                f"Login successful for email: {email}"
            )

            return {
                "access_token": access_token,
                "refresh_token": refresh_token,
                "token_type": "bearer",

                "user": {
                    "id": str(user.id),
                    "email": user.email,
                    "roles": roles
                }
            }

        except HTTPException:
            raise

        except SQLAlchemyError as e:

            logger.error(
                f"Database error during login: {str(e)}"
            )

            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="Database error during login"
            )

        except Exception as e:

            logger.error(
                f"Unexpected login error: {str(e)}"
            )

            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="Unexpected login error"
            )
    @staticmethod
    def refresh_access_token(
        refresh_token: str
    ):

        payload = decode_access_token(
            refresh_token
        )

        if payload.get("type") != "refresh":

            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid refresh token"
            )

        user_id = payload.get("sub")

        new_access_token = create_access_token({
            "sub": user_id
        })

        return {
            "access_token": new_access_token,
            "token_type": "bearer"
        }