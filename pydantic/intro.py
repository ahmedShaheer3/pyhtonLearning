# Pydantic is one of the most popular Python libraries for data validation, data parsing, and schema definition. It lets you define the shape of your data using Python type hints, and then automatically validates incoming data against that schema
from pydantic import BaseModel


class User(BaseModel):
    id: int
    name: str
    is_active: bool

# pydantic will automatically validate the data against the schema
# it also try to convert the data to the correct type
# like id is int but we are passing a string so it will convert it to int
# but we type "101a" then it will raise a validation error beacuse a is not a number
input_data = {
    'id': "101",
    "name": "John Doe",
    'is_active': True
}
print(f"input_data is {input_data}")

print(f"Type of input_data is {type(input_data)}")

# ** is used to unpack the dictionary into keyword arguments
# same as ...User in js
# always unpack the dictionary into keyword arguments
user = User(**input_data)