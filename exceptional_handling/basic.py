# this is wrong becasue the except cated everything and we are not handling the specific error
try:
    value = 10 / 0
except: # this is wrong becasue it catched everything and we are not handling the specific error 
    # it also catch the base exception like keyboard interup and sys error which is bad practice
    print("Error occurred: Division by zero")
# this is safe beacuse it catched every error
try:
    value = 10 / 0
except ZeroDivisionError:
    print("Error occurred: Division by zero")

# we can also cathc the whole error object like in js
try:
    value = 10 / 0
except ZeroDivisionError as e:
    print(f"Error occurred: {e}")
    print(f"type of error is {type(e)}")

# we can also have multi line exception unlike in js we have only one exception and just to check their instnaces
try:
    num = int("hello")          # could throw ValueError
    result = 10 / num           # could throw ZeroDivisionError
    my_list = [1, 2, 3]
    print(my_list[10])   
except ValueError as e:
    print(f"Invalid number: {e}")
except ZeroDivisionError as e:
    print(f"Division error: {e}")
except IndexError as e:
    print(f"Index error: {e}")
print("End of program")
# we can also use group of type in except block like this:
try:
    num = int("hello")          # could throw ValueError
    result = 10 / num           # could throw ZeroDivisionError
    my_list = [1, 2, 3]
    print(my_list[10])   
except (ValueError, ZeroDivisionError, IndexError) as e:
    print(f"Invalid number: {e}")
print("End of program")

# if noe exception is raised then what we have a else block in python to execute the code after the try block
# else only catch the exception if it is raised in the try block
try:
    num = int("hello")          # could throw ValueError
    result = 10 / num           # could throw ZeroDivisionError
    my_list = [1, 2, 3]
    print(my_list[10])   
except (ValueError, ZeroDivisionError, IndexError) as e:
    print(f"Invalid number: {e}")
else:
    print("No exception occurred")
print("End of program")


try:
    result = 10 / 0
except ZeroDivisionError:
    print("Division by zero occurred")
else: # runs only if NO exception (optional)
    print("No exception occurred")
finally: # ALWAYS runs — cleanup (optional)
    print("This will always execute")

# we can also raise custom exception like this:

def divide (a , b):
    if b == 0:
        raise ValueError("Division by zero is not allowed")
    return a / b

try:
    value = divide (10 , 0)
except ValueError as e:
    print(f"Error occurred: {e}")
    raise  # re-raise the exception to the caller
else:
    print(f"Exception raised but no exception caught")

# instad of using finally we can use the with keyword to open a file and close it automatically
try:
    textFile = open("file.txt", "r")
    data = textFile.read()
finally: # this will work but not the best practice as we have to close in finally evertime
    textFile.close()
    ### ----------------------- ###
    # context managers
    ### ----------------------- ###
# this is the best practice as it will close the file automatically this 
# this way we can avoid try and finclly
# f.close() happens automatically, even if an exception occurs
with open("file.txt") as f:
    data = f.read()