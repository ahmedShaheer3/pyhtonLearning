from app.security import decode_refresh_token
from app.users.service import verify_password
from sqlmodel import Session
from app.users.service import get_user_by_email
from fastapi import HTTPException, status
from app.security import create_access_token, create_refresh_token
from app.exceptions import AppError, ErrorCode


def login(session: Session, email: str, password: str) -> dict:
    # first getting user data by email
    user = get_user_by_email(session, email)

    # checking if user is present and password had been matched or not
    if not user or not verify_password(password, user.hashed_password):
        raise AppError(ErrorCode.INVALID_CREDENTIALS)
    # checking if user is active or not
    if not user.is_active:
        raise AppError(ErrorCode.USER_NOT_ACTIVE)

    return {
        "access_token": create_access_token({"sub": str(user.id)}),
        "refresh_token": create_refresh_token({"sub": str(user.id)}),
        "token_type": "bearer",
    }



def refresh(refresh_token: str) -> dict:
    # decode validates signature, expiry, and type claim
    payload = decode_refresh_token(refresh_token)

    return {
        "access_token": create_access_token({"sub": payload["sub"]}),
        "refresh_token": create_refresh_token({"sub": payload["sub"]}),
        "token_type": "bearer",
    }
