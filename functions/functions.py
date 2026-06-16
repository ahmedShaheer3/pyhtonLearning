import time
# ============================================
# 5. Pass by object reference
# ============================================

def modify_list(list):
    list.append(18) # mutate the original list

def reassign_list(list):
    list = [1,2,3,4,5] # creating local binding origina; doesnt change

original = [4,5,6]
modify_list(original)
print(f"After modify: {original}")    # ['hello', 'added inside function']

reassign_list(original)
print(f"After reassign: {original}")  # ['hello', 'added inside function'] — unchanged!
print()


def printMyName(firstName = "John", lastName = "Doe"):
    print(f"My name is {firstName} {lastName}")

printMyName("shaheer", "ahmed")

# this is a bad practice because the items list is created only once and then it is used for all the calls
def addItem(item, items = []):
    items.append(item)
    return items

print(addItem("apple")) # ['apple']
print(addItem("banana")) # ['apple', 'banana']
print(addItem("cherry")) # ['apple', 'banana', 'cherry'] this means the items list is not being created for each call same liust is being used for all the calls


# ✅ CORRECT — use None as default
# always assign a default value to the parameter if it is not provided for list must provide the None as default value
def addItem(item, items = None):
    if items is None:
        items = []
    items.append(item)
    return items

print(addItem("apple")) # ['apple']
print(addItem("banana")) # ['apple', 'banana']
print(addItem("cherry")) # ['apple', 'banana', 'cherry'] this means the items list is not being created for each call same liust is being used for all the calls``
# ============================================
# Key argumenets
# ============================================
def create_user(name, age, city):
    return {
        "name": name,
        "age": age,
        "city": city,
    }

print(create_user("shaheer", 25, "Karachi")) # order matters here
print(create_user(age=25, city="Karachi", name = "shaheer")) # key arguments are used to pass the arguments by name here order doesnot matter
# Mixed — positional first, then keyword
create_user("Shaheer", city="Karachi", age=25)
# create_user(name="Shaheer", 25, "Karachi")  # SyntaxError if firstagymenbt is keyword argument then after tgar all had to follow the keyword arguments
# ============================================
# *args and **kwargs
# ============================================
# *args — collects extra POSITIONAL arguments into a TUPLE
def addNumbers(*args):
    for num in args:
        print(f"number is {num}")
    print(f"args is {args}")
    print(f"Type of args is {type(args)}")
    return sum(args)

print(addNumbers(1, 2, 3, 4, 5)) # 15
print(addNumbers(1, 2, 3, 4, 5, 6, 7, 8, 9, 10)) # 55

# this will collect extra KEYWORD arguments into a DICTIONARY
def create_user(**kwargs):
    print(f"kwargs is {kwargs}") # {'name': 'shaheer', 'age': 25, 'city': 'karachi'}
    print(f"Type of kwargs is {type(kwargs)}") # <class 'dict'>
    for key, value in kwargs.items():
        print(f"key is {key} and value is {value}") # name is shaheer and age is 25 and city is karachi
    return kwargs # {'name': 'shaheer', 'age': 25, 'city': 'karachi'}

print(create_user(name="shaheer", age=25, city="karachi"))
# ============================================
# Flexible function call
# ============================================
# *args and **kwargs are used to pass extra arguments to the function
def flexible(required, *args, **kwargs):
    print(f"required is {required}")
    print(f"args is {args}") # (1, 2, 3, 4)
    print(f"kwargs is {kwargs}") # {'name': 'shaheer', 'age': 25, 'city': 'Karachi'}
    print(f"Type of args is {type(args)}") # <class 'tuple'>
    print(f"Type of kwargs is {type(kwargs)}") # <class 'dict'>

print(f"This is flexible function call",{flexible("required",1,2,3,4, name="shaheer",age=25, city="Karachi")})
numbers = [1,2,3,4,5]
print(addNumbers(*numbers))
user_data = {"name": "shaheer", "age":25, "city":"Karachi"}
create_user(**user_data)

def get_user_data():
    return "shaheer", 23, "karachi"  # this will return a tuple (name, age, city)

name, age, city = get_user_data()
print(f"name is {name} and age is {age} and city is {city}")
# ============================================
# Lambda functions
# ============================================
# they are anonymous functions that can be used to define a small function that can be used once
# the syntax is lambda arguments: expression
# they ar inline functions that can be used to define a small function that can be used once

double = lambda x: x * 2
add = lambda x, y: x + y

print(double(10)) # 20
print(add(10, 20)) # 30
# Sorting a list of dictionaries by age
names = ["shaheer", "ahmed", "ali", "ahmed", "shaheer"]

names.sort(key=lambda name: name.lower())
print(f"Lower namer are {names}")
# ============================================
# closures functions
# ============================================
# Python closure — function remembers its enclosing scope
# closuer is a function that taske argument and returna custimize function
def make_multiplier(factor):
    def multiply(number):
        return number * factor  # factor is "closed over"
    return multiply
# double hold the reference of mutiple function and it will multiply the number of factor whihc is 2 in this case
double = make_multiplier(2) # the make_multipleir functions dief only the factor remain still in the meory beacuse it eiiner function hold refernce
triple = make_multiplier(3)

print(double(5))   # 10
print(triple(5))   # 15
# ============================================
# Decorators functions
# ============================================
# a decorator is a function that taskes function as a argumenet and return function of itself
# converting above functionto into a decorator function
# what we have make_multiplier func that takes a argument 
# support we want to add ha logging to this function to print the time taken to execute the function
def make_multiplier(factor):
    def multiply(number):
        print(f"Multiplying {number} by {factor}-- start time {time.time()}")
        result = number * factor  # factor is "closed over"
        print(f"Multiplying {number} by {factor}-- end time {time.time()}")
        return result
    return multiply

double = make_multiplier(2)
print(double(5)) # 10 but with logging


# but imaginwe have several function to log  either add this to every function or just make it decorator
def make_multiplier_decorator(func):
    def wrapper(*args, **kwargs):
        print(f"Function {func.__name__} started at {time.time()}")
        result = func(*args, **kwargs)
        print(f"Function {func.__name__} ended at {time.time()}")
        return result
    return wrapper

# converting above function to a decorator function
# by using @ its actually make_multiplier_decorator(multiply_outer)
# func = multiply_outer
# warpper is created and then it has the refence of func and gets return 
# the the make_multiplier_decorator destryoped but the func ref remain in the memory
@make_multiplier_decorator
def multiply_outer(number,factor):
    return number * factor  

# now since we have used @ so that means we are actuyly calling the wrapper function with with eh arguments passed to the function
multiply_outer(5, 2) # 10 but with logging

# Without decorator — repetitive code
#def get_users():
#    start = time.time()           # repeated
#    users = db.query("SELECT *")
#    print(f"took {time.time()-start}s")  # repeated
#    return users

#def get_posts():
#    start = time.time()           # repeated AGAIN
#    posts = db.query("SELECT *")
#    print(f"took {time.time()-start}s")  # repeated AGAIN
#    return posts

# With decorator — write the timing logic ONCE
#def timer(func):
#    def wrapper(*args, **kwargs):
#        start = time.time()
#        result = func(*args, **kwargs)
#        print(f"{func.__name__} took {time.time()-start}s")
#        return result
#    return wrapper
# Both functions now have timing — zero repeated code
# auth decorator

def check_auth(func):
    def wrapper(*args, **kwargs):
        user_role = kwargs.pop("user_role",None)
        print(f"Checking authentication for {func.__name__}")
        if user_role != "admin":
            print(f"User {user_role} is not authorized to access {func.__name__}")
            return None
        else:
            return func(*args, **kwargs)
    return wrapper

@check_auth
def get_user (userId):
    return f"User {userId} is authenticated"

get_user("1234", user_role="admin")

# this is more better version 
def required_role(role):
    def decorator(func):
        def wrapper(*args, **kwargs):
            user_role = kwargs.pop("user_role", None)
            if user_role != role:
                print(f"User {user_role} is not authorized")
                return None
            return func(*args, **kwargs)
        return wrapper       # ← must be at decorator level, NOT inside wrapper
    return decorator

@required_role("admin")
def get_user(userId):
    return f"User {userId} is authenticated"

get_user("1234", user_role="admin")