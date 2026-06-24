# computed field is a field that is computed based on other fields
# it will be calculated only when the field is accessed
from pydantic import BaseModel, computed_field, Field




class Product(BaseModel):
    price:float
    quantity:int

# two decorator to make the field computed
    @computed_field
    @property
    def total_price(self) -> float:
        return self.price * self.quantity



class Booking(BaseModel):
    user_id:int
    room_id:int
    nights:int = Field(
        ...,
        ge=1,
        le=30,
        description="The number of nights to book",
        examples=[1, 30]
    )
    rate_per_night:float

    @computed_field
    @property
    def total_price(self) -> float:
        return self.nights * self.rate_per_night


booking = Booking(user_id = 123, room_id = 456, nights = 10, rate_per_night = 100)
print(booking.total_price) # this is a propoetr now like we have leanred in the setter and getter methohds
