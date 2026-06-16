import sys

class Chai:
    def __init__(self , sweetness, milk, spiecs):
        self.swetness = sweetness
        self.milk = milk
        self.spiecs = spiecs
    def prepare(self):
        print(f"Preparing a {self.swetness} chai with {self.milk} milk and {self.spiecs} spiecs.")
    def sip(self):
        print("Sipping the chai...")
    def add_sugar(self,amout):
        print(f"Adding {amout} sugar to the chai.")
        print(sys.version)
my_chai = Chai("medium", "whole", ["cardamom", "ginger"])
my_chai.prepare()
my_chai.sip()
my_chai.add_sugar(2)

print(sys)