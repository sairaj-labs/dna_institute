from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from src.genome_project.db.session import get_db

from src.genome_project.users.user_service import UserService

from src.genome_project.users.user_schema import (
    UserCreateSchema,
    UserResponseSchema
)
from src.genome_project.users.user_schema import (
    UserProfileResponseSchema
)
from src.genome_project.auth.auth_dependency import (
    get_current_user
)

router = APIRouter(
    prefix="/users",
    tags=["Users"]
)

@router.get(
    "/profile",
    response_model=UserProfileResponseSchema
)
def get_profile(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):

    return UserService.get_user_profile(
        db=db,
        user_id=current_user.id
    )