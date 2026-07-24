import sys
def get_numbers():
    return [1, 2, 3, 4, 5]

numbers = get_numbers()
print(numbers) # [1, 2, 3, 4, 5]
print(type(numbers)) # <class 'list'>
#all 5 number are sitiing in the ram memory
# imagine you have 1 million of these numbers it will be a waste of memory
# What if the list was 10 million numbers? You'd allocate memory for all 10 million even if you only needed the first 3.
# GENERATOR SOLVE THIS PROBLEM they produc one at a time and not all at once

def get_numbers_generator():
    print("Starting to generate numbers")
    print("Generating number 1")
    yield 1
    print("Generating number 2")
    yield 2
    print("Generating number 3")
    yield 3
    print("Generating number 4")
    yield 4
    print("Generating number 5")
    yield 5

numbers_generator = get_numbers_generator()
print(numbers_generator) # <generator object get_numbers_generator at 0x7f0000000000>
print(type(numbers_generator)) # <class 'generator'>

 #for to call it we use next() function

print(next(numbers_generator)) # Now it run until first yeild 
 # it will print "Starting to generate numbers"
 # and then it will pause and return 1

print(next(numbers_generator)) # Now it run until second yeild 
 # it will print "Starting to generate numbers"
 # and then it will pause and return 2
 # The function actually frozen between yeild
 # every time we do next() it will resume the function from the last yeild and continue from there uptil the next yeild
#but as this is inerable we could also use for loop to iterate through the generator

for number in numbers_generator:
    print(number)
# pyhton will automatically call next() for us and pause the function between each yeild
# it will print the numbers 1, 2, 3, 4, 5

########################################################
### More memory efficient way to do this is to use generator
########################################################

# this is normal function
# # List — stores ALL 1 million numbers in RAM 
big_list = [i for i in range(1_000_000)]

list_size = sys.getsizeof(big_list)
print(f"List size: {list_size} bytes")

def big_gen():
    for i in range(1_000_000):
        yield i

gen = big_gen()
gen_size = sys.getsizeof(gen)
print(f"Generator size: {gen_size} bytes")


print(f"List size:      {list_size:,} bytes (~8MB)")
print(f"Generator size: {gen_size} bytes (~200 bytes)")
print(f"Ratio: {list_size // gen_size}x more memory for list")

########################################################
### Preserve State between calls
########################################################
# this will preserve the state between calls
# current is local variable but it will be preserved between calls
def counter(start, step):
    current = start # local variable
    while True:
        yield current # pause, return current value and resume to next here on next call
        current += step # resume here current still exits


gen = counter(start=10, step=5)
print(next(gen)) # 10
print(next(gen)) # 15
print(next(gen)) # 20
print(next(gen)) # 25
print(next(gen)) # 30
print(next(gen)) # 35
print(next(gen)) # 40
print(next(gen)) # 45
print(next(gen)) # 50
print(next(gen)) # 55


def get_db():
    print("Connecting to database")
    db = "db_connected"
    try:
        yield db
    finally:
        print("Closing database connection")

# fastapi uses generators to handle database connections
# FastAPI does roughly this internally:
gen = get_db()
db = next(gen)            # "1. opening DB..."
print(f"2. route using: {db}")
gen.close()             # "3. closing DB..."


# Why use generators:
# 1. Memory efficiency  — produce values one at a time
# 2. Infinite sequences — counters, streams
# 3. Setup/cleanup      — yield in middle, finally for cleanup
#    (this is exactly what FastAPI uses)