def modify(lst, num):
    lst.append(4)
    num = num + 10


my_list = [1, 2, 3]
my_num = 10
modify(my_list, my_num)

print(f"my_list is {my_list}") # this will print [1,2,3,4]
print(f"my_num is {my_num}") # this will print 10 beacuse the num is not modified in the function

# A tuple containing a mutable list
a = (1,2, [3,4])
print(f"a is before modify {id(a)}") # this will print the id of the tuple
a[2].append(5)
print(f"a is after modify {id(a)}") # this will print the id of the tuple
print(f"a is {a}") # this will work beacuse it containe a mutable list so it will be modified
# a[0].append(6) # tthis will not work beacuse the tuple is immutable so it will not be modified
print(f"a is {a}") # this will print (1,2,[3,4,6])


a = [1,2,3]
print(f"a is before modify {id(a)}") # this will print the id of the list
b = a[:] # this will create a new list with the same values as a
print(f"b is before modify {id(b)}") # this will print the id of the list
b.append(4)
print(f"a is {a}") # this will print [1,2,3]
print(f"b is {b}") # this will print [1,2,3,4]
