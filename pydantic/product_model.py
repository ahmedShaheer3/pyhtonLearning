# importing the base model from pydantic
from pydantic import BaseModel

# defining the prodcut model with pydantic
class Product(BaseModel):
    id:int
    name:str
    price: float
    is_stock: bool = True

# always remember that pydanctic will always try to convert the data to the correct type
# like "123" => 123 (int)
# "true" => True (bool) etc
    

# creating the prodcut one with the default values
product_one = Product(id=1, name="Laptop", price = 1000, is_stock=True) # this is fine
# creating the prodcut two witg the deafualt vales but the is_strock valye is not privided
product_two = Product(id=2, name="Mouse", price = 100) # this is fine
# this is not fine because the id is not provided and it is required
# product_three = Product(name="keyboard") # this is not fine because the id is not provided and it is required