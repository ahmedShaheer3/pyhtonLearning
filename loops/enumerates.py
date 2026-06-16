menu = ["tea", "coffee", "snacks"]

print("Using simple for loop:",enumerate(menu))

for index, item in enumerate(menu, start=1):
    print(f"Item {index} is {item}")