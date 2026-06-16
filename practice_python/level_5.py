import time

def timer(func):
    def wrapper(*args,**kwargs):
        start_time = time.time()
        result = func(*args,**kwargs)
        end_time = time.time()
        print(f"Slow functions took: {end_time - start_time} seconds")
        return result
    return wrapper

@timer
def slow_function():
    time.sleep(2)
    return "Done......!"

print(slow_function())

def retry(max_retires=3):          # ← takes the CONFIG (not the function)
    def decorator(func):            # ← takes the FUNCTION
        def wrapper(*args, **kwargs):  # ← takes the function's ARGUMENTS
            for attempt in range(max_retires):
                try:
                    result = func(*args, **kwargs)
                    return result   # success — return immediately
                except Exception as e:
                    print(f"  Attempt {attempt + 1} failed: {e}")
            print(f"  All {max_retires} attempts failed!")
            return None
        return wrapper
    return decorator

@retry(max_retires=3) # this is a decorator that will retry the function if it fails
def unstable_api():
    import random
    if random.random() < 0.7:
        raise ConnectionError("API failed")
    return "success"

print(unstable_api())