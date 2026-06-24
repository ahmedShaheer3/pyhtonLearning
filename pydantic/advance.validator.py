from pydantic import BaseModel, field_validator, model_validator
from datetime import date


class Person(BaseModel):
    first_name: str
    last_name: str

# mutiple fields validation
    @field_validator("first_name","last_name")
    def validate_name(cls, v):
        if not v.istitle():
            raise ValueError("Name must be title case")
        return v

class User(BaseModel):
    email: str

    @field_validator('email')
    def normalize_email(cls, v):
        return v.lower().strip()

# this validation is called before the validation is applied to the field
class Product(BaseModel):
    price: str

    @field_validator('price', mode='before')
    def parse_price(cls, v):
        if isinstance(v, str):
            return float(v.replace('$', ''))


class DateRange(BaseModel):
    start_date: datetime
    end_date: datetime


    @model_validator(mode='after')
    def validate_date_range(cls, values):
        start_date = values.get('start_date')
        end_date = values.get('end_date')
        if start_date and end_date and start_date > end_date:
            raise ValueError("Start date must be before end date")
        return values