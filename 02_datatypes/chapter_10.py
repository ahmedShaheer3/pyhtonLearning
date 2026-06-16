#dictionaries

chai_order = dict(type="Masala Chai", size="Large", sugar=2)
print(f"Chai order is: {chai_order}")

chai_reciepe = {}
chai_reciepe["water"] = 200
chai_reciepe["tea leaves"] = 50
chai_reciepe["milk"] = 100
chai_reciepe["sugar"] = 2

print(f"Recipe base: {chai_reciepe['milk']}")
del chai_reciepe["milk"]
print(f"Recipe after deleting milk: {chai_reciepe}")
print(f"Is sugar in the order?: {'milk' in chai_order}")

print(f"Order details (keys): {chai_order.keys()}")
print(f"Order details (values): {chai_order.values()}")