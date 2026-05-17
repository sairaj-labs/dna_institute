from fastapi import (
    APIRouter,
    Depends,
)
from fastapi.security import OAuth2PasswordRequestForm

from sqlalchemy.orm import Session

from src.genome_project.db.session import get_db

from src.genome_project.auth.auth_service import AuthService

from src.genome_project.auth.auth_schema import (
    UserBase,
    LoginTokenResponse,
    RefreshTokenRequest,
    NewAccessTokenResponse,
)

from src.genome_project.users.user_schema import (
    RegisterResponseSchema,
)
from src.genome_project.auth.auth_dependency import require_roles

router = APIRouter(
    prefix="/auth",
    tags=["Auth"]
)


@router.post(
    "/register",
    response_model=RegisterResponseSchema
)
def register(
    data: UserBase,
    db: Session = Depends(get_db)
):
    return AuthService.register_user(
        db=db,
        payload=data
    )


@router.post(
    "/login",
    response_model=LoginTokenResponse
)
def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):
    return AuthService.login_user(
        db=db,
        email=form_data.username,
        password=form_data.password
    )


@router.post(
    "/refresh",
    response_model=NewAccessTokenResponse
)
def refresh_token(
    data: RefreshTokenRequest
):
    return AuthService.refresh_access_token(
        refresh_token=data.refresh_token
    )

@router.get(
    "/candidate"
)
def candidate_route(
    current_user=Depends(
        require_roles(["CANDIDATE"])
    )
):
    return {
        "message": "Welcome CANDIDATE! You have access to this route."
    }