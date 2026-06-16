def getInput(prompt:str) -> str:
    return input(prompt)

def validate_data(name:str,email:str) -> None:
    if not isinstance(name,str) or not isinstance(email,str):
        raise TypeError("Name and email must be string")

def save_to_db(name:str,email:str) ->None:
    print(f"Saving {name} with email: {email} to database.....!")


def register_user():
    name = getInput("Enter your name: ")
    email = getInput("Enter your email: ")
    print(f"User registered: {name}, {email}")
    validate_data(name,email)
    save_to_db(name,email)
    
register_user()