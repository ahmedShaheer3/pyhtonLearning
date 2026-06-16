# Its almost like two constructors in a class
# one is for normal class initialization and other is for class  initialization but with different data type

class ChaiOrder:
    def __init__ (self, tea_type, sweetness, size):
        self.tea_type = tea_type
        self.sweetness = sweetness
        self.size = size

    # you need to add a self in class method
    # This is used so that you can create an instance of the class using a dictionary or any other data type
    # here cls refers to the class itself
    # cls is like a reference to the class
    @classmethod
    def from_dict(cls, order_data):
        #  this is almost internally calling the constructor from the same class
        # this cls is referring to the ChaiOrder class iam passing teh whole value of the class vriable
        return cls(
            order_data['tea_type'],
            order_data['sweetness'],
            order_data['size']
        )
    
    @classmethod
    def from_string(cls, order_data):
      tea_type, sweetness, size = order_data.split('-')
      return cls(tea_type, sweetness, size)
    



order1 = ChaiOrder.from_dict({"tea_type": "Masala", "sweetness":"Medium", "size":"Large"})
order2 = ChaiOrder.from_string("Masala-Medium-Large")

print(order1.__dict__)
print(order2.__dict__)