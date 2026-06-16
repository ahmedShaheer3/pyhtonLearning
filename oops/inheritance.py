class BaseChai:
    def __init__(self,type_):
        self.type_ = type_

    def prepare(self):
        print(f"Preparing {self.type_} chai.....")

# when inheriting you can pass the parent class in the parentheses
class MasalaChai(BaseChai):
    def add_spices(self):
        print("Adding cadamon, ginger, cloves")


# this is composition we can use the base chai class inside the class
class ChaiShop:
    # we are not adding () as we are not inheriting here just refernecing to use it some other time
    chai_cls = BaseChai

# also intialing the base chai also
    def __init__(self):
        self.chai = self.chai_cls("Regular")

    def serve_chai(self):
        print(f"Serving {self.chai.type_} chai in the shop.")
        self.chai.prepare()


# inheriting the ChaiShop class and composition of MasalaChai class
class FancyChaiShop(ChaiShop):
    chai_cls = MasalaChai

shop = ChaiShop()
Fancy = FancyChaiShop() 

shop.serve_chai()
Fancy.serve_chai()

# FancyChaiShop inherits the behavior from ChaiShop,
# but overrides which chai class (chai_cls) is used.
# So when __init__ runs, it instantiates MasalaChai, not BaseChai.
# At that exact moment:

# Python builds a new class object FancyChaiShop.

# It inherits everything from ChaiShop.

# But it overrides the class attribute chai_cls with MasalaChai.

# Then later, when you call FancyChaiShop(),
# the interpreter already knows:

# For this subclass, chai_cls = MasalaChai, not BaseChai.
Fancy.chai.add_spices()