########################################################
# Abstract Classes in Python
########################################################
# interface is like a contract that says you have to implement this method
from abc import ABC, abstractmethod

class PaymentGateway(ABC): # ABC = Abstract Base Class
# now every class that inherits from PaymentGateway must implement the charge and refund methods
    @abstractmethod
    def charge(self, amount):  # MUST implement this
        """Charge a payment for an order"""
    
    @abstractmethod
    def refund(self, transaction_id):  # MUST implement this
        """Refund a payment for an order"""
        pass

    def log(self,message):    # regular method — inherited for FREE
       print(f"[PaymentGateway] {message}")


# ❌ Forget to implement a method? Python catches it IMMEDIATELY
# class BrokenGateway(PaymentGateway):
#    def charge(self, amount):
#        pass
    # forgot refund()!



class StripeGateway(PaymentGateway):
    def charge(self, amount):
        self.log(f"Charging ${amount} via Stripe")
        return {"status": "success", "amount": amount}

    def refund(self, transaction_id):
        self.log(f"Refunding {transaction_id}")
        return {"status": "refunded"}

class PayPalGateway(PaymentGateway):
    def charge(self, amount):
        self.log(f"Charging ${amount} via PayPal")
        return {"status": "success", "amount": amount}

    def refund(self, transaction_id):
        self.log(f"Refunding {transaction_id} via PayPal")
        return {"status": "refunded"}

class HBLGateway(PaymentGateway):
    def charge(self, amount):
        self.log(f"Charging ${amount} via HBL")
        return {"status": "success", "amount": amount}

    def refund(self, transaction_id):
        self.log(f"Refunding {transaction_id} via HBL")
        return {"status": "refunded"}

# NOW checkout() doesn't need to know WHICH gateway it is
# it just knows it HAS charge() and refund() — the contract guarantees it
def checkout(amount, gateway: PaymentGateway):
    # don't care if it's Stripe, PayPal, or HBL
    # just call charge() — it's GUARANTEED to exist
    result = gateway.charge(amount)
    print(f"Payment result: {result}")

# Swap gateways without touching checkout() at all
checkout(99.99, StripeGateway())   # works
checkout(99.99, PayPalGateway())   # works
checkout(99.99, HBLGateway())      # works

# Tomorrow client wants UBL bank added?
class UBLGateway(PaymentGateway):
    def charge(self, amount):
        return {"status": "success", "amount": amount}
    def refund(self, transaction_id):
        return {"status": "refunded"}

checkout(99.99, UBLGateway())   # works immediately, checkout() unchanged!



########################################################
# Multi inheritance in Python
########################################################
class A:
    def hello(self):
        return "Hello from A"

class B(A):
    def hello(self):
        return "Hello from B"

class C(A):
    def hello(self):
        return "Hello from C"

class D(B, C):      # inherits from BOTH B and C
    pass

d = D()
print(D.__mro__)
print(d.hello())    # Which hello() runs? B or C?
# Python uses C3 Linearization — searches left to right, depth first:
# (<class 'D'>, <class 'B'>, <class 'C'>, <class 'A'>, <class 'object'>)
# (<class 'D'>, <class 'B'>, <class 'C'>, <class 'A'>, <class 'object'>)
#         ↑           ↑           ↑           ↑               ↑
#      check D    check B     check C     check A         check object
#      no hello   HAS hello! ← FOUND! stops here
d.hello() # "Hello from B" — B is found first in MRO