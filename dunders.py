########################################################
# Dunders in Python
########################################################

class Money:
    def __init__(self, amount, currency = "USD"):
        self.amount = amount
        self.currency = currency


a = Money(100)
b = Money(200)

print(a) # print(a) → <__main__.Money object at 0x10f3c2d50>
print(b) # print(b) → <__main__.Money object at 0x10f3c2d50>
#print(a + b)    # TypeError: unsupported operand type for +
#print(a == b)   # False ← WRONG! comparing memory addresses not amounts
#print(a > b)    # TypeError: '>' not supported
# the issue is pyhton doesnt know how to add two Money obvject and how to compare them
# thats where dundars cam in you override the default behavior of the + and == and > operators
# by defining the __add__, __eq__, and __gt__ methods

########################################################
# str method
########################################################

class Money:
    def __init__(self, amount, currency = "USD"):
        self.amount = amount
        self.currency = currency
# __str__ is a dunder method that is used to return a string representation of the object
# with out his the output of print(a) is like <__main__.Money object at 0x7f846c130b10>
# but using this pyhton overloading function we can teach pyhton how to print the object
    def __str__(self):
        return f"{self.amount} {self.currency}"

    def __add__(self, other):
        # self  = the LEFT side  (a in: a + b)
        # other = the RIGHT side (b in: a + b)

        if self.currency != other.currency:
            raise ValueError("Can't add different currencies")

        return Money(self.amount + other.amount, self.currency)

    def __eq__(self, other):
        return self.amount == other.amount and self.currency == other.currency

    def __gt__(self, other):
        return self.amount > other.amount

    def __lt__(self, other):
        return self.amount < other.amount

    def __ge__(self, other):
        return self.amount >= other.amount

a = Money(100) # 100 USD
b = Money(200) # 200 USD

print(a)
print(b)
print(f"I have {a}") 
print(repr(a))
result = a + b
print(result)
print(a == b)
print(a > b)
print(a < b)
print(a >= b)
print(a <= b)