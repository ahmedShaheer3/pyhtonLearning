class Dog:
    tricks = [] # this is a class attribute

    def __init__(self, name):
        self.name = name

    def add_trick(self, trick):
#self is the instance, but attribute lookup is not limited to instance attributes only. When you write self.tricks, Python searches in this order:
#The instance (dog1, dog2, …)
#The class (Dog)
#Parent classes
#Since neither dog1 nor dog2 has its own tricks, Python finds Dog.tricks — the class attribute.
        self.tricks.append(trick)


dog1 = Dog("Buddy")
dog2 = Dog("Max")
dog1.add_trick("roll over")
dog2.add_trick("play dead")
print(dog1.tricks) # this will print ['roll over', 'play dead']
print(dog2.tricks) # this will print ['roll over', 'play dead']
print(Dog.tricks) # this will print ['roll over', 'play dead']
# the soulion is to put the trick form class attrbute to instance attribute moved into __init__ method


class A:
    def greet(self):
        return "A"

class B(A):
    def greet(self):
        return "B"

class C(A):
    def greet(self):
        return "C"

class D(B,C):
    pass

print(D().greet()) # this will print "B"
print(D.__mro__) # this will print the method resolution order
# (<class 'D'>, <class 'B'>, <class 'C'>, <class 'A'>, <class 'object'>)
#         ↑           ↑           ↑           ↑               ↑
#      check D    check B     check C     check A         check object
#      no hello   HAS hello! ← FOUND! stops here


class BankAccount:
    def __init__(self, balance = 0):
        self._balance = balance

    def deposit(self, amount):
        self._balance = self._balance + amount

    def withdraw(self, amount):
        self._balance = self._balance - amount

    @property
    def balance(self):
        return self._balance

    @balance.setter
    def balance(self, amount):
        if amount < 0:
            raise ValueError("Balance cannot be negative")
        self._balance = amount

    def __repr__(self):
        return f"BankAccount(balance={self._balance})"

    def __add__(self, other):
        return self._balance + other._balance
        






