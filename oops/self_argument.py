class Chaicup:
    size = 150
 # constructor when creating a object it can also create variable
    def __init__(self,type_,size):
        self.type_ = type_
        self.size = size
# self is the reference of all properties and methods of the class
    def describe(self):
        return f"This cup has a size of {self.size}ml with type {self.type_}."

cup = Chaicup("Masala",150)
print(cup.describe())
print(cup.size)

 # as the cup is the reference of the class we can also pass it manually
print(Chaicup.describe(cup))  # manually passing the reference