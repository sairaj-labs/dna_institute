from uuid import UUID
from sqlalchemy.orm import Session

from src.genome_project.users.user_model import User


class UserRepository:

    @staticmethod
    def create_user(
        db: Session,
        first_name: str,
        last_name: str,
        email: str,
        password: str,
        degree: str,
        title: str,
        passing_year: int,
        degree_certificate_url: str = None
    ):

        user = User(
            first_name=first_name,
            last_name=last_name,
            email=email,
            password=password,
            degree=degree,
            title=title,
            passing_year=passing_year,
            degree_certificate_url=degree_certificate_url
        )

        db.add(user)
        db.commit()
        db.refresh(user)

        return user

    @staticmethod
    def get_user_by_email(
        db: Session,
        email: str
    ):

        return (
            db.query(User)
            .filter(User.email == email)
            .first()
        )

    @staticmethod
    def get_user_by_id(
        db: Session,
        user_id: UUID
    ):

        return (
            db.query(User)
            .filter(User.id == user_id)
            .first()
        )

    @staticmethod
    def get_all_users(
        db: Session
    ):

        return db.query(User).all()