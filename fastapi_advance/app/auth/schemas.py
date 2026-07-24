from pydantic import BaseModel, EmailStr

# what the client sends to POST /auth/login
class LoginRequest(BaseModel):
    email: EmailStr
    password: str

# what the client sends to POST /auth/refresh
class RefreshRequest(BaseModel):
    refresh_token: str

# what the server returns after login or refresh
class TokenResponse(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"
    # token_type is always "bearer" — it tells the client to send it as
    # "Authorization: Bearer <token>". This is the OAuth2 convention.