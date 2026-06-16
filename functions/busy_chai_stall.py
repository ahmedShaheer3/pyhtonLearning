def print_order(name: str, chai_type: str) -> None:
    # if not isinstance(chai_type,str):
    #     raise TypeError("chai_type must be a string")
    print(f"Order for {name}: with {chai_type} chai is ready!")


print_order("Shaheer", "Masala")
print_order("Shaheer", 3)