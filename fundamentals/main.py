# ============================================
# 1. Everything is an object — verify it
# ============================================
x = 42
print(f"Value: {x}")
print(f"Type: {type(x)}")          # <class 'int'>
print(f"ID (memory address): {id(x)}")
print(f"Size in bytes: {x.__sizeof__()}")
print(f"Bit length: {x.bit_length()}")  # int is a real object with methods!
print(f"Binary representation: {bin(x)}")
print("Everything is a object in Python")
# ============================================
# 2. Immutable — number rebinding
# ============================================
# in python number are immitabel means hey cannot be change after they are created
a = 10
print(f"a = 10 and its id is {id(a)}") #4330860800
# this will not update the value of a, it will create a new object with the new value with new addres the previous will stii
# exist in the memory untile the garbage collector collects it.
a = 20
print(f"a = 20 and its id is {id(a)}") #4330861120
print()
# ============================================
# 3. Mutable — list modification in place
# ============================================
my_list = [1,2,3,4,5]
print(f"my_list  = {my_list} and its id is: {id(my_list)}") #4298741888
# in python list are mutable means they can be change after they are created
my_list.append(6)
# this will update the value of my_list, it will not create a new object with the new value with new addres the previous will stii
# exist in the memory untile the garbage collector collects it.
print(f"my_list after appending 6 = {my_list} and its id is: {id(my_list)}") #4298741888
print()
# ============================================
# 4. LEGB scope demo
# ============================================
outer_var ="I am outer variable"

def outer():
    enclosing_var = "Iam closing variable"
    print(f"enclosing_var before update id is: {id(enclosing_var)}") #4310791920
    def inner():
        local_var = "Iam local variable"
        # this is the new variable now in this inner scope not the outer variable
        # updating the vraibel will not update it it will create another variable with new addres
        # globle reaches all the way up to the module-level (G scope), skipping everything in between.
        # nonlocal reaches up to the nearest enclosing function (E scope), skipping global. in this case is the outer function only
        # One more key difference — nonlocal requires an enclosing function variable to exist. global will create the variable if it doesn't exist:
        # enclosing_var = "Iam closing variable updated"
        # global enclosing_var = "Iam global variable updated" # this will update the value of the global variable mean the upper variable
        # but still the id will change beacause the object it new
        print(f"local_var: {local_var}")
        print(f"enclosing_var: {enclosing_var}") # 4310766640
        print(f"enclosing_var after update id is: {id(enclosing_var)}")
        print(f"outer_var: {outer_var}")

    inner()
    print(f"enclosing_var: {enclosing_var}") # 4310791920
    # print(f"local_var is outer scope is not accessible here {local_var}") # NameError: name 'local_var' is not defined
    print(f"enclosing_var after update id is: {id(enclosing_var)}")
outer()
print()
# ============================================
# 5. Global vs local variables
# ============================================