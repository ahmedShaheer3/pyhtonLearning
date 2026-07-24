from typing import Annotated
from uuid import UUID
from fastapi import APIRouter, Query, status
from app.database import SessionDep
from app.users import service
from app.users.schemas import UserCreate, UserUpdate, UserPublic
from app.dependencies import CurrentUser


# this router is mini fastapi for on domain endpoints
# every route has users prefix
# group all the api routes under the users domain
user_router = APIRouter(prefix="/users",tags=["users"])

# this is route attacht the create_user to the post api
# the reposne model will automatically be serialized into a json response also return  only the desired fields
@user_router.post("/",response_model=UserPublic, status_code=status.HTTP_201_CREATED)
def create_user(user:UserCreate, session: SessionDep):
    return service.create_user(session, user)


# getting current user data
@user_router.get("/me",response_model=UserPublic)
def get_current_user(current_user: CurrentUser):
    return current_user

# getting user by id
@user_router.get("/{user_id}",response_model=UserPublic)
def get_user(user_id:UUID, session: SessionDep):
    return service.get_user_by_id(session, user_id)



# getting all users
@user_router.get("", response_model=list[UserPublic])
def list_users(session: SessionDep, skip:Annotated[int, Query(ge=0)] = 0, limit:Annotated[int, Query(ge=1,le=100)] = 10):
    return service.get_all_users(session, skip, limit)

# updating user data
@user_router.patch("/{user_id}", response_model=UserPublic)
def update_user(user_id:UUID, user:UserUpdate, session:SessionDep):
    return service.update_user(session, user_id, user)

# deleteing the user data
@user_router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user(user_id:UUID, session:SessionDep):
    service.delete_user(session, user_id)