order_amount = int(input("Enter the order amount: "))

print(f"Order amount is: {type(order_amount)}")

# ternary operator
delivery_fees = 0 if order_amount > 300 else 30
print(f"Delivery fees is : {delivery_fees}")
