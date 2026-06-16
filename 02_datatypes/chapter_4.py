# Boolean data type
isBoiling = True
stri_count = 5
total_actions = stri_count + isBoiling #upcasting
print(f"Total actions: {total_actions}")

#changing 0 and 1 into True and False
# there are only somehting values which are false 0 and None
milk_pressent = 1
print(f"Is there milk? {bool(milk_pressent)}") #True
milk_pressent = 0
print(f"Is there milk? {bool(milk_pressent)}") #False
milk_pressent = 11
print(f"Is there milk? {bool(milk_pressent)}") #True

water_hot = True
tea_added = False

print(f"Can serve the tea? {water_hot and tea_added}")
print(f"Can serve the tea? {water_hot or tea_added}")