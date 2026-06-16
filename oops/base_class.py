class Chai:
    def __init__(self,type_,strength):
        self.type_ = type_
        self.strength = strength


# class GingerChai(Chai):
#     def __init__(self,type_,strength,spice_level):
#         self.type_ = type_
#         self.strength = strength
#         self.spice_level = spice_level

# class GingerChai(Chai):
#     def __init__(self,type_,strength,spice_level):
#         # explicit call
#         Chai().__init__(type_,strength)
#         self.spice_level = spice_level



class GingerChai(Chai):
    def __init__(self,type_,strength,spice_level):
        # super call to avoid repetition
        super().__init__(type_,strength)
        self.spice_level = spice_level

########################################################
###Mutable Default Arguments in python
########################################################
class Team:
    # mutabale deafult on the class are shared across all instances
    # so it means updating the value of the mutable default argument will affect all the instances
    members = [] # a shared mutable list

a = Team() # a and b are two different objects but they share the same mutable list
b = Team()
a.members.append("John") # this instance adding value into memebrs
print(a.members) # ['John']
print(b.members) # ['John']
#for this the soultion is put the shared data typye into init
class Team:
    def __init__(self):
        self.members = []

a = Team()
b = Team()
a.members.append("John")
print(a.members)
print(b.members)