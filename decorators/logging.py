from functools import wraps

def log_activity(func):
    @wraps(func)
    def wrapper(*args,**kwargs):
        print(f" Calling function: {func.__name__}")
        result = func(*args,**kwargs)
        print(f"Finished calling the function '{func.__name__}' was called.")
        return result
    return wrapper

@log_activity
def brew_chai(type, milk = "no"):
    print(f"Brewing {type} chai.... {milk}")

brew_chai("Masala")