import sys
sugar_amount = 2
print(f"Adding {sugar_amount} sugar to the chai.")
sugar_amount = 12
print(f"Adding {sugar_amount} sugar to the chai.")
print(f"Python version: {sys}")
print(f"ID of 2 is {id(2)}")
print(f"ID of 2 is {id(12)}")
a = 2
b = a
print(id(a), id(b))  # same object

a = 12
print(id(a))  # now points to a different object
print(id(b))  