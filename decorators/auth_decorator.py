from functools import wraps

def require_admin(func):
    # we are doing this to preserve all of the meta data of the original function
    @wraps(func)
    def wrapper(user_role,*args, **kwargs):
        if user_role != "admin":
            print("Access denied. Admin can access it only")
            return None
        else:
            print("Access granted. Welcome admin")
            return func(user_role,*args, **kwargs)
    return wrapper

@require_admin
def access_tea_inventory(role):
    print(f"Access granted in tea inventory {role}")

access_tea_inventory("guest")
access_tea_inventory("admin")
