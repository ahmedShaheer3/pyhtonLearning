########################################################
### Attribute Shadowing in python
########################################################
# this mean when you create a instance attribute with the same name as the class attribute, the instance attribute will shadow the class attribute
# the instance has an attribute with the same name as one on the class. The instance version hides the class version.
 # the class value is still there, but you can't see it through that instance while the instance has its own copy.
 # if you want to see the class attrbutes then must should dleet the instrnace attribute and then the class attribute will be visible
class Dog:
    # this is class attribute
    species = "Canine"
    def __init__(self, name, age):
        # this is instance attribute
        self.name = name
        self.age = age
# theese ara ttrbites 
# first pyhton check attrbites in instance if not foud then it check in the class
buddy = Dog("Buddy", 3)
buddy.name = "Buddy"
buddy.age = 3 
print(buddy.species)
# this is attribte shadowing and it will not effect the class attribute
buddy.species = "bulldog"
print(buddy.species)
#now if we want to see the class attribute then we need to delete the instance attribute
del buddy.species
print(buddy.species)
# this is instance attrubte and it will not effect the class attribute
buddy.ears = "Long"
print(buddy.ears)
# now deleteig the instanece atributes
del buddy.ears
print(buddy.ears) # this is will create an error becasue the instance attribute is deleted


print(buddy.name)
print(buddy.age)
