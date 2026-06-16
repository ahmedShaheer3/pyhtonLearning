########################################################
# Composition in Python
########################################################
# HAS-A relationships
class Address:
    def __init__(self, city, country):
        self.city = city
        self.country = country


    def str(self):
        return f"{self.city}, {self.country}"

class Role:
    def __init__(self, name, permissions):
        self.name = name
        self.permissions = permissions

    def can(self, permission):
        return permission in self.permissions

# IS-A relationships
class User:
    def __init__(self, name, email, city, country):
        self.name = name
        self.email = email
        self.address = Address(city, country)    # HAS-A address
        self.role = Role("viewer", ["read"])     # HAS-A role

    def __repr__(self):
        return f"User(name={self.name}, email={self.email}, address={self.address}, role={self.role})"

class AdminUser(User): # IS-A relationship
    def __init__(self, name, email, city, country):
        super().__init__(name, email, city, country)
        self.role = Role("admin", ["read", "write", "delete"])
    
    def delete_user(self, user):
        if self.role.can("delete"):
            return f"Admin {self.name} deleted user {user.name}"
        else:
            return f"Admin {self.name} cannot delete user {user.name}"


# Usage
user = User("Shaheer", "s@test.com", "Karachi", "Pakistan")
admin = AdminUser("Ahmed", "a@test.com", "Dubai", "UAE")

print(user.address)                  # Karachi, Pakistan
print(user.role.can("delete"))       # False
print(admin.role.can("delete"))      # True
print(admin.delete_user(user))       # Ahmed deleted Shaheer

# IS-A checks
print(isinstance(admin, AdminUser))  # True
print(isinstance(admin, User))       # True  — AdminUser IS A User
print(isinstance(user, AdminUser))   # False — User is NOT an AdminUser