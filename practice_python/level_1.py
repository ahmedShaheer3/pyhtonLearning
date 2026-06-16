print("Hello, World!")
x = 10
print(f"id of x is {id(x)}")
x = 20
print(f"id of x is {id(x)}")
# both id will be different because this immutble mens the x now reference to new object with new memory addres
#4369853008
#4369853328

a = [1, 2, 3]
b = a
b.append(4)
print(f"a is {a}")
print(f"b is {b}")
# both a and b will be [1, 2, 3, 4] because b is a reference to the same list as a
# so when we append 4 to b, it is also appended to a

a = "hello"
b = "hello"

print(f"a == b is {a == b}") # this is be true as this compare to the string value
print(f"a is b is {a is b}")# this is true as this compare to the memory address and botht are differen objects
# == compare the value and data type and is compare the memory address


#def add_item(item, items = []):
#    items.append(item)
#    return items

def add_item(item, items = None):
    if items is None:
        items = []
    items.append(item)
    return items

print(add_item("apple")) # [apple]
print(add_item("banana")) # [banana]
print(add_item("cherry")) # [cherry]
# this is not correct as this will add the item diectly on the list every time when function is called  as first time the lis is [] right but on the second the items already have the list conatining apple [apple]
# right appraoch is use the None as default value for the list so that every time the function is called the list is created new and not the same list with the previous items
