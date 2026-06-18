x = 10

def foo():
  #  global x
    print(f"x is {x}")
    x = 20
foo() # this will raise an error because x is not defined in the local scope
# correct is to define the x either globally variabl or local scope variavle like
# global x

def outer():
    count = 0
    def inner():
        #nonlocal count
        count = count +1
        return count
    return inner


counter = outer()
print(counter()) # this will cause an error because the count is not defined in the local scope
# correct bechavour is not define ht vraible use non_local keyord to use outer scope count vraible

# 
functions = []
for i in range(3):
    functions.append(lambda: i)

print(f" value of i is {i}") # i is a global scope now beacuse  for llop dont have nay scope so the vraible goes to oute scope 
# th puter scope of for is module level so it becomes global scope and i value is 2 now
# NOW you call them:
print(f" value of functions[0] is {functions[0]()}")  # looks up i → i is 2 now → returns 2
print(f" value of functions[1] is {functions[1]()}")  # looks up i → i is 2 now → returns 2
print(f" value of functions[2] is {functions[2]()}")  # looks up i → i is 2 now → returns 2
#  this is aclasur probel because all of these function point to same addres of i and in the end i value in 2
# thats why every time we call the function we get the same value of i which is 2
# correct soyltion is this
functions = []
for i in range(3):
    functions.append(lambda i = i: i)


print(f" value of functions[0] is {functions[0]()}")  # looks up i → i is 2 now → returns 0
print(f" value of functions[1] is {functions[1]()}")  # looks up i → i is 2 now → returns 1
print(f" value of functions[2] is {functions[2]()}")  # looks up i → i is 2 now → returns 3


 