from fastapi import APIRouter

from app.database import SessionDep
from app.auth.schemas import LoginRequest, RefreshRequest, TokenResponse
from app.auth import service
from app.users.schemas import UserPublic
from app.dependencies import CurrentUser

auth_router = APIRouter(prefix="/auth", tags=["Auth"])


@auth_router.post("/login", response_model=TokenResponse)
def login(data: LoginRequest, session: SessionDep):
    return service.login(session, data.email, data.password)


@auth_router.post("/refresh", response_model=TokenResponse)
def refresh(data: RefreshRequest):
    return service.refresh(data.refresh_token)


@auth_router.get("/me", response_model=UserPublic)
def get_me(current_user: CurrentUser):
    return current_user