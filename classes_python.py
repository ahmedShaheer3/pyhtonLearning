########################################################
# Classes in Python
########################################################
class Users:
    # contructor
    def __init__(self, name, age):
        self.name = name
        self.age = age
 # self would be always the first argument in the method
 # you dont need to pass the self argument when you call the method but you have to declare it
    def greate(self):  # self is REQUIRED — Python passes it automatically
        return f"Hello, my name is {self.name} and I am {self.age} years old"


user = Users("John", 30)
print(user.greate()) # Python does: User.greet(user) under the hood self = user
########################################################
#classmethohds vs static method vs instance mehtods
########################################################
class Users:
    # these are class variables and they are shared by all instances of the class
    species = "Canis familiaris"
    count = 0
    def __init__(self, name, age): # this is an instance method
        # instance variables are unique to each instance of the class
        # bacaust of self as self  =  current instance
        self.name = name
        self.age = age
        Users.count += 1
    # this is an instance method because it is bound to the instance of the class
    # it needed slef as always the first argument
    def greet(self): # this is an instance method
        return f"Hello, my name is {self.name} and I am {self.age} years old"
    
    def get_info(self): # this is an instance method
        return f"{self.name} is {self.age} years old"
    # this is class methond it can be called without creating an instance of the class
    # the first argument is the cls whihc is the class itself
    @classmethod
    def get_count(cls): # this is a class method because it is bound to the class not the instance
        # cls = Dog class itself, NOT a specific dog
        # has NO access to self.name, self.age etc
        return f"There are {cls.count} users"
    @classmethod
    def from_birth_year(cls, name, birth_year):
        # ALTERNATIVE CONSTRUCTOR — this is the main use case
        # cls(name, age) is same as Users(name, age)
        age = 2026 - birth_year
        return cls(name, age)   # creates a new instance of the class
    @staticmethod
    def validate_age(age):
         # no self, no cls
        # just a utility function that LIVES in the class
        # could be a regular function outside the class
        # but logically belongs here
        return isinstance(age, int) and age >= 0 # this will return True if the age is an integer and greater than or equal to 0 otherwise it will return False

# in order to calal the instance method you need to create an instance of the class
# you cannot call the instance methodh directky like Users.greet() this will give yuou and error
user1 = Users("John", 30)
user2 = Users("Jane", 25)
user3 = Users("Jim", 35)
# Alternative constructor — create User from birth year instead of age
user4  = Users.from_birth_year("John", 1990) # this will create a new instance of the class and return it

print(Users.get_count()) # directly calling the class method without creating an instance of the class
# this will create a new instance of the class and return it
print(Users.from_birth_year("John", 1990)) # directly calling the class method without creating an instance of the class
print(user1.greet())
print(user2.greet())
print(user3.greet())
print(user1.get_info())
print(user2.get_info())
print(user3.get_info())
########################################################
# Inheritance vs composition
########################################################
class Animal:
    def __init__(self,name):
        self.name = name

    def eat(self):
        return f"{self.name} is eating"
    def sleep(self):
        return f"{self.name} is sleeping"
    def make_sound(self):
        return f"{self.name} is making a sound"

class Dog(Animal):
    def bark(self):
        return f"{self.name} is barking"

class Cat(Animal):
    def meow(self):
        return f"{self.name} is meowing"

class Bird(Animal):
    def fly(self):
        return f"{self.name} is flying"

class Fish(Animal):
    def swim(self):
        return f"{self.name} is swimming"
        

dog = Dog("Buddy")
print(dog.eat())            # Bruno is eating  — inherited from Animal
print(dog.bark())           # Bruno says Woof! — Dog's own method
print(isinstance(dog, Animal))   # True — Dog IS AN Animal
print(isinstance(dog, Dog))   # True — Dog IS A Dog
print(isinstance(dog, Cat))   # False — Dog IS NOT A Cat
print(isinstance(dog, Bird))   # False — Dog IS NOT A Bird
print(isinstance(dog, Fish))   # False — Dog IS NOT A Fish

# HAS-A: a Car HAS AN Engine
class Engine:
    def __init__(self, horsepower):
        self.horsepower = horsepower

    def start(self):
        return f"Engine with {self.horsepower}hp started"

    def stop(self):
        return "Engine stopped"

class Car:                  # Car HAS-A Engine
    def __init__(self, brand, horsepower):
        self.brand = brand
        # this will create a new instance of the Engine class and assign it to the engine attribute
        #  Engine.__init__ is called HERE creates a NEW Engine object stored inside car as an attribute
        self.engine = Engine(horsepower)    # ← composition

    def start(self):
        return f"{self.brand}: {self.engine.start()}"  # delegates to engine

car = Car("Toyota", 150)
print(car.start())          # Toyota: Engine with 150hp started
print(car.engine.horsepower)  # 150

# Car is NOT an Engine
print(isinstance(car, Engine))   # False

#Use INHERITANCE (IS-A) when:
  #✅ Child is truly a type of parent
  #✅ Child needs parent's behavior
  #✅ Makes sense to say "X is a Y"

  #Dog IS AN Animal ✅
  #Car IS A Vehicle ✅
  #AdminUser IS A User ✅

#Use COMPOSITION (HAS-A) when:
 # ✅ Object contains another object
#  ✅ You want to reuse behavior without being that type
  #✅ Makes sense to say "X has a Y"

  #Car HAS AN Engine ✅
  #User HAS AN Address ✅
  #Order HAS A PaymentMethod ✅