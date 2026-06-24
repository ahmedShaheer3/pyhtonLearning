from pydantic import BaseModel, ConfigDict
from typing import List, Dict, Any
from datetime import datetime



class Address(BaseModel):
    street: str
    city: str
    zip_code: str

class User(BaseModel):
    id: int
    name: str
    email: str
    is_active: bool = True
    created_at: datetime = datetime.now()
    address: Address
    tags: List[str] = []

    model_config = ConfigDict(
        json_encoders={datetime: lambda v: v.strftime("%Y-%m-%d %H:%M:%S")}
    )

user = User(
    id = 1,
    name = "shaheer ahmed",
    email = "shaheer@gmail.com",
    created_at = datetime.now(),
    address = Address(street = "123 Main St", city = "New York", zip_code = "10001"),
    tags = ["developer", "python", "data"],
    is_active = True
)


user_dict = user.model_dump() # this will convert into the dict format
print(user_dict)


user_json = user.model_dump_json() # this will convert into the json format
print(user_json)


user_json = user.model_dump_json() # this will convert into the json format
print(user_json)


user_json = user.model_dump_json() # this will convert into the json format
print(user_json)