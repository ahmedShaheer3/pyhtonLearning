from typing import Annotated
from app.middleware import user_id_ctx 
# Annotated lets us combine a type hint with Depends() into a reusable alias

from uuid import UUID
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
# HTTPBearer = tells FastAPI to look for "Authorization: Bearer <token>" header
# HTTPAuthorizationCredentials = the object it returns, with .credentials = the token string
# also adds the lock icon in /docs UI so you can test protected routes

from app.database import SessionDep
from app.security import decode_access_token
from app.users.models import User
from app.exceptions import AppError, ErrorCode

# this will extract the bearer token form authetnication
# if token is missig fast api will raise and 401 Unauthorized error
security_scheme = HTTPBearer()

# this function will get the current user from the database
def get_current_user(credentials: Annotated[HTTPAuthorizationCredentials, Depends(security_scheme)],session:SessionDep) -> User:
    # first if get decode the token 
    payload = decode_access_token(credentials.credentials)

    # gettigt e userd id from the payload
    user_id = payload.get("sub")
    # checking if the user id is present
    if not user_id:
        raise AppError(ErrorCode.INVALID_TOKEN)   

    # getting user data from the database
    user = session.get(User, UUID(user_id))
    # checking if the user is present in the database
    if not user:
        raise AppError(ErrorCode.USER_NOT_FOUND)
    # checking if the user is active
    if not user.is_active:
        raise AppError(ErrorCode.USER_NOT_ACTIVE)
    
    # setting the user id to the context variable
    user_id_ctx.set(str(user.id))
    # returning user object
    return user

# this is resubale dependyc to get the current user
# type alias — use this on any route that needs authentication
# instead of writing Depends(get_current_user) everywhere
CurrentUser = Annotated[User, Depends(get_current_user)]
# usage in a router:
#   def get_me(current_user: CurrentUser):
#       return current_user
# FastAPI sees Depends(get_current_user), which triggers Depends(security_scheme) + SessionDep
# the whole chain fires automatically — one type hint protects the route
