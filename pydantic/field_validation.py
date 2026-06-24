# custome filed validation
from pydantic import BaseModal, Field, field_validator, model_validator


class User(BaseModal):
    username: str


    # custom validation for single field
    @field_validator("username")
    def validater_username(cls, v):
        if len(v) < 4:
            raise ValueError("Username must be at least 4 character long")
        return v


class SignData(BaseModal):
    password: str
    confirm_password: str

# custom modal validation for password and confirm password
    @model_validator(mode="after")
    def validate_password(cls, values):
        if values.password != values.confirm_password:
            raise ValueError("Password and confirm password do not match")
        return values
