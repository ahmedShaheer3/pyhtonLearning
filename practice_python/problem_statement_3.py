# Q3: Inventory System
# Write an Inventory class that:

# Stores products as a dict (name: quantity)
# add_product(name, quantity) — adds or updates product
# remove_product(name, quantity) — removes quantity, raises ValueError if not enough stock
# __contains__ — enables "laptop" in inventory
# __len__ — enables len(inventory) returning number of unique products
# __repr__ showing all products

# pythoninv = Inventory()
# inv.add_product("laptop", 10)
# inv.add_product("mouse", 5)
# inv.remove_product("laptop", 3)
# print("laptop" in inv)    # True
# print(len(inv))            # 2
# print(inv)                 # Inventory({'laptop': 7, 'mouse': 5})
# inv.remove_product("mouse", 10)  # ValueError: Not enough stock!

class Inventory:
    # calling constructors
    def __init__(self,products = None):
        # if products is not None, then use the products otherwise use an empty dictionary
        self.products = products if products is not None else {}
# adding a product wiht the namme and quantity
# it will be like this: inv.add_product("laptop", 10)
# {
#     "laptop": 10,
#     "mouse": 5
# }
    def add_product(self,name,quantity):
        # if the product is already in the dictionary, then update the quantity
        # otherwise add the product to the dictionary
        if name in self.products:
            self.products[name] += quantity   # adds to existing
        else:
            self.products[name] = quantity    # new product
        return self.products

        
# remove the the product quntity  from the iunventory
    def remove_product(self,name,quantity):
        # getting the product quantity from the dictionary
        product = self.products.get(name)
        print(f"product is {product}")
        # if the product is not in the dictionary, then raise a ValueError
        if name not in self.products:
            raise KeyError(f"Product '{name}' not found")
        if self.products[name] < quantity:
            raise ValueError(f"Not enough stock! Only {self.products[name]} {name} available")
        self.products[name] -= quantity
        # remove product completely if quantity reaches 0
        if self.products[name] == 0:
            del self.products[name]



    # it will rwturn all the uniqie products in the inventory
    def __len__(self):
        return len(self.products)

    def __repr__(self):
        return f"Inventory({self.products})" # it will return the inventory object with the products

    def __contains__(self, product):
        return product in self.products # it will return True if the product is in the inventory otherwise False


inv = Inventory()
inv.add_product("laptop",10)
inv.add_product("mouse",5)
inv.add_product("keyboard",3)
inv.add_product("monitor",4)
print(inv) # Inventory({'laptop': 10, 'mouse': 5, 'keyboard': 3, 'monitor': 4})
inv.remove_product("laptop",3)
print(inv) # Inventory({'mouse': 5, 'keyboard': 3, 'monitor': 4})

print(len(inv)) # 4
print("laptop" in inv) # True
print("mouse" in inv) # True
print("keyboard" in inv) # True
print("monitor" in inv) # True
print("printer" in inv) # False


