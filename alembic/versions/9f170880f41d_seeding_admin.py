"""seeding admin

Revision ID: 9f170880f41d
Revises: dc7deeb73e1a
Create Date: 2026-05-16 23:33:23.931198

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
import uuid

from genome_project.utils.password_handler import hash_password
from genome_project.utils.constants import ADMIN_ROLE_ID
# revision identifiers, used by Alembic.
revision: str = '9f170880f41d'
down_revision: Union[str, Sequence[str], None] = 'dc7deeb73e1a'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade():

    connection = op.get_bind()


    hashed_password = hash_password("admin123")

    # -----------------------------
    # INSERT ADMIN USER
    # -----------------------------

    connection.execute(
        sa.text(
            """
            INSERT INTO users (
                id,
                first_name,
                last_name,
                email,
                password,
                degree,
                title,
                passing_year,
                degree_certificate_url,
                certification_lost
            )
            VALUES (
                :admin_user_id,
                :first_name,
                :last_name,
                :email,
                :password,
                :degree,
                :title,
                :passing_year,
                :degree_certificate_url,
                :certification_lost
            )
            """
        ),
        {
            "admin_user_id": uuid.uuid4(),
            "first_name": "Admin",
            "last_name": "Administrator",
            "email": "admin@gmail.com",
            "password": hashed_password,
            "degree": "Administration",
            "title": "Super Admin",
            "passing_year": 2024,
            "degree_certificate_url": None,
            "certification_lost": False
        }
    )
    
def downgrade() -> None:
     connection = op.get_bind()
     connection.execute(
        sa.text(
            """
            DELETE FROM users
            WHERE email = 'admin@gmail.com'
            """
        )
    )
