from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.schemas.user_schema import (
    RegisterUser,
    LoginUser,
    UserResponse,
    TokenResponse
)
from app.services.auth_service import AuthService


router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)


@router.post(
    "/register",
    response_model=UserResponse
)
def register(
    user: RegisterUser,
    db: Session = Depends(get_db)
):
    return AuthService.register(
        db=db,
        name=user.name,
        email=user.email,
        password=user.password
    )


@router.post(
    "/login",
    response_model=TokenResponse
)
def login(
    user: LoginUser,
    db: Session = Depends(get_db)
):
    token = AuthService.login(
        db=db,
        email=user.email,
        password=user.password
    )

    return {
        "access_token": token,
        "token_type": "bearer"
    }