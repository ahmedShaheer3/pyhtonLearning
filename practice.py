from abc import ABC, abstractmethod
from dataclasses import dataclass

# 1. Dataclass for clean models
@dataclass
class Products:
    name: str
    price: float
    stock: int = 0

    # this is a property method that is used to get the is_available attribute
    # this is getter it make the method toa property object called is_available
    @property
    def is_available(self):
        return self.stock > 0

# 2. Abstract base
# this is an abstract class that is used to create a repository for the products
class Repository(ABC):
# these are the abstract methods  which are must be implemented by the child classes
    @abstractmethod
    def find(self, id):
        pass

    @abstractmethod
    def save(self, item):
        pass

# 3. Concrete implementation with dunder methods
class ProductRepo(Repository):
    def __init__(self):
        self._products = {} # this is a dictionary that is used to store the products

    def find(self, name):
        return self._products.get(name)

    def save(self, product):
        self._products[product.name] = product

    def __len__(self):
        return len(self._products)

    def __contains__(self, product):
        return product in self._products

    def __repr__(self):
        return f"ProductRepo({self._products})"

# Testing everyhting
repo = ProductRepo()

repo.save(Products("Laptop", 1000, 10))
repo.save(Products("Phone", 500, 20))

print(repo)                          # ProductRepo(2 products)
print(len(repo))                     # 2
print("Laptop" in repo)             # True
print(repo.find("Laptop"))          # Product(name='Laptop', price=999.99, stock=5)
print(repo.find("Laptop").is_available)  # True
print(repo.find("Mouse").is_available if repo.find("Mouse") else "Product not found")