########################################################
# Classes in Python
########################################################

class User:
    def __init__(self,firstName,lastName,age):
        self.firstName = firstName
        self.lastName = lastName
        # using _age beacuse we have setter if age if we dont use _age pyhton will call the setter of ti
        #age lives on the CLASS as a property object. _age lives on the INSTANCE as the actual value. When you access user.age, Python intercepts it through the property object and calls your getter/setter.
        self._age = age
 # by defining the getter and setter methods we can access the attributes like an attribute, not a method call
    @property # this is getter method
    def full_name(self): # creates a PROPERTY OBJECT called full_name
        """Getter — accessed like an attribute, not a method call"""
        return f"{self.firstName} {self.lastName}"

    @full_name.setter # this is setter method
    def full_name(self, name):
        """Setter — accessed like an attribute, not a method call"""
        self.firstName, self.lastName = name.split(" ")

    @property # this is getter method
    def age(self):
        """Getter — accessed like an attribute, not a method call"""
        return self._age

        # ❌ INFINITE RECURSION — don't do this!
#@age.setter
#def age(self, value):
#    self.age = value    # self.age = triggers the SETTER again!
#                        # which calls self.age = again
#                        # which calls self.age = again
#                        # RecursionError!
# use _ age to avoid this issue
    @age.setter # this is setter method
    def age(self, value):
        """Setter — accessed like an attribute, not a method call"""
        if value < 0:
            raise ValueError("Age cannot be negative")
        self._age = value

user = User("shaheer", "ahmed", 20)

print(user.full_name) # this will call the getter method
user.full_name = "shaheer khan" # this will call the setter method
print(user.full_name)
print(user.age) # this will call the getter method
print(user.__dict__) # this will return the dictionary of the object
print(User.__dict__['full_name']) # this will return the class of the object

########################################################
# Public private and protected
########################################################
# in pyhton declringa attribute as __ or _ is a convention not a rule
# by convention if you want to make an attribute private you should use __ and if you want to make it protected you should use _
class BacnkAccount:
    def __init__(self,owner,balance):
        self.owner = owner
        self.__balance = balance # this is a private attribute
        self._key=12345 # this is a protected attribute

account = BacnkAccount("John", 1000)

print(account.__balance) # this will raise an AttributeError because __balance is a private attribute
print(account._key) # this will return the value of the protected attribute
