from pydantic import BaseModel, EmailStr, Field
from uuid import UUID
from datetime import datetime

# what client sends to CREATE a user
class UserCreate(BaseModel):
    username: str
    email: EmailStr
    first_name: str
    last_name: str | None = None
    password: str = Field(min_length=8, max_length=100, description="Password must be at least 8 characters long")

# what client sends to UPDATE a user
class UserUpdate(BaseModel):
    username: str | None = None
    first_name: str | None = None
    last_name: str | None = None
    password: str = Field(min_length=8, max_length=100, description="Password must be at least 8 characters long")

# what client receives from GET a user
class UserPublic(BaseModel):
    id: UUID
    username: str
    email: EmailStr
    first_name: str
    last_name: str | None = None
    created_at: datetime
    updated_at: datetime
    timezone: str
    is_active: bool
    
    model_config = {"from_attributes": True}