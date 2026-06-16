class AuthError(Exception): # inherting from exception class
    pass # this means the class is empty and we can add a message to the exception

class NotFoundError(Exception):
    pass

class ValidationError(Exception):
    # constructor
    def __init__(self,field,message):
        # initlazing variables
        self.field = field
        self.message = message
        # calling super constructor to pass the message to the exception
        super().__init__(f"{field} - {message}")
    
def get_user(user_id):
    if not user_id:
        raise ValidationError("user_id","User ID is required")
    if(user_id == "123"):
        return {"id":user_id,"name":"John","email":"john@example.com"}
    else:
        raise NotFoundError("user_id","User not found")

try:
    user = get_user("123")
    print(f"User is {user}")
except ValidationError as e:
    print(f"Validation error: {e}")
except NotFoundError as e:
    print(f"Not found error: {e}")
except Exception as e:
    print(f"An error occurred: {e}")
else:
    print(f"User is found")
finally:
    print("End of program")