########################################################
###Class in python
########################################################

class Chai:
    def __init__(self, type_, sweetness, size):
        self.type_ = type_
        self.sweetness = sweetness
        self.size = size

    def prepare(self, noOfCups):
        print(f"Preparing {noOfCups} cups of {self.type_}  with sweetness {self.sweetness} and size {self.size}.")


chai = Chai("Masala Chai", "Sweet", "Large")
chai.prepare(2)
Chai.abc = 10
print(Chai.abc)
########################################################
### Interinace in python
#######################################

class MasalaChai(Chai):
    ## constructor
    def __init__(self, type_,sweetness,size,spice_level):
        # calling pareant constructor
        super().__init__(type_,sweetness,size)
        self.spice_level = spice_level

    def spice_level(self):
        print(f"The spice level of {self.type_} is {self.spice_level}.")