num = 20
numList = [1, 2, 3, 4, 5]
nameList = ["John", "Jane", "Jim", "Jill", "Jack"]
spiceSet = {"salt":1, "pepper":2, "cinnamon":3, "nutmeg":4, "clove":5}

print(f"num is {num}")
# ============================================
# 4. LEGB scope demo
# ============================================
outer_var = "Iam global (G)"

def outer():
    enclosing_var = "Iam enclosing (E)"

    def inner():
        local_var = "Iam local (L)"
        print(f"Accessing local_var: {local_var}")
        print(f"Accessing enclosing_var: {enclosing_var}")
        print(f"Accessing global_var: {outer_var}")
        print(len)

    inner()
outer()

# accessing the global variable in the inner function
def outer():
    enclosing_var = "Iam enclosing (E)"
    def inner():
        local_var = "Iam local (L)"
        # global keyword is used to modify the global variable
        # this mean the vraible is not create in this scope it used th global outer_var vraible
        global outer_var 
        outer_var = "Iam global and being modified (G)"
        print(f"Accessing local_var: {local_var}")
        print(f"Accessing enclosing_var: {enclosing_var}")
        print(f"Accessing global_var: {outer_var}")
        print(len)
    inner()
outer()

# accessing the outer vraible in the inner functions
def outer():
    enclosing_var = "Iam enclosing (E)"
    def inner():
        local_var = "Iam local (L)"
        # its not creating the new varibale is used the oute varibale but for nonLocal work only on 
        # clising function means they should have  an outer function for this
        # "rebind the outer variable to this new object" instead of creating a separate local variable.
        nonlocal enclosing_var
        print(f"Accessing local_var: {local_var}")
        print(f"Accessing enclosing_var: {enclosing_var}")
        print(f"Accessing global_var: {outer_var}")
        # this is B the builting scope you already have at any scope level these are defined by the pyhton it self not by the user
        print(len)
    inner()
outer()

# B — Built-in: print, len, int, type, id are all in this scope
# Python finds them LAST in the LEGB chain
# the len is the B means its a built in scope funtion
print(f"the lenght of nameList is  {len(nameList)}")

# we are modifying the built in scope function
# it will create a new local variable with the same name as the built in function
len = f"I jsut broke the len function (B)"

# we are deleting the shadowed len function
del len
print(f"now the len function is {len(nameList)}")



def broken():
    # this will print the global num variable
    print(num)
    # but this will creata a local variable with the same name as the global variable
    # and cause an error because the local is being used before declaration
    # num = 10


# calling the broken function
broken()

def broken():
    global num
    # this will print the global num variable
    print(num)
    # this will modify the global num variable and ot cause the error
    # beacuse we have first import the gloabl vraible and then modify it
    num = 10


# calling the broken function
broken()

