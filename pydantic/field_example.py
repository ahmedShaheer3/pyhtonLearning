from pydantic import BaseModel
from typing import Optional, List, Dict

#we can use pydantic as well as tge typing module to define the schema of the data



class Cart(BaseModel):
    user_id: int
    items:List[str]
    quantities: Dict[str, int]

# we can define tge by deafult values a well as we can make the  it is optional also
class Blog_Post(BaseModel):
    title:str
    content:str
    image_url: Optional[str] = None


cart_data = {
    "user_id": 1,
    "items": ["Laptop", "Mouse", "Keyboard"],
    "quantities": {"Laptop": 1, "Mouse": 2, "Keyboard": 3}
}


cart = Cart(**cart_data)
print(cart)