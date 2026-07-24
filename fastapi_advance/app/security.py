import jwt
from datetime import datetime, timedelta, UTC
from fastapi import HTTPException, status
from app.config import settings


# this function will create the access token
def create_access_token(data:dict, expires_delta: timedelta | None = None) -> str:
    # using copy so the original data wont change
    to_encode = data.copy()

    # setting up expiring date for the token
    expire = datetime.now(UTC) + (expires_delta or timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES))

    # adding the expire date and type of token to the data
    to_encode.update({"exp": expire, "type": "access"})

    # this will encode and retunr the jwt token
    return jwt.encode(to_encode, settings.SECRET_KEY, algorithm=settings.ALGORITHM)


# this function will create the access token
def create_refresh_token(data:dict) -> str:
    # using copy so the original data wont change
    to_encode = data.copy()

    # setting up expiring date for the token
    expire = datetime.now(UTC) + timedelta(days=settings.REFRESH_TOKEN_EXPIRE_DAYS)

    # adding the expire date and type of token to the data
    to_encode.update({"exp": expire, "type": "refresh"})

    # this will encode and retunr the jwt token
    return jwt.encode(to_encode, settings.REFRESH_SECRET_KEY, algorithm=settings.ALGORITHM)

# this function will decode the access token an retunr the payload
def decode_access_token(token: str) -> dict:
    try:
        # this willnot only decode but alse check if the token is expire or not or if token valid or not and retunr the dict
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
        # checking if the token is type of access
        if payload.get("type") != "access":
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token type")
        return payload
    # this is raise when the token is expired
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Access token has expired")
    # this is raise when then token had bad signature or malformend token  or any missing clain wrong algorithem
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid access token")



# this function will decode the access token an retunr the payload
def decode_refresh_token(token: str) -> dict:
    try:
        # this willnot only decode but alse check if the token is expire or not or if token valid or not and retunr the dict
        payload = jwt.decode(token, settings.REFRESH_SECRET_KEY, algorithms=[settings.ALGORITHM])
        # checking if the token is type of access
        if payload.get("type") != "refresh":
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token type")
        return payload
    # this is raise when the token is expired
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Refresh token has expired")
    # this is raise when then token had bad signature or malformend token  or any missing clain wrong algorithem
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid refresh token")

