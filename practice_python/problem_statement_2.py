import time



def rate_limite(calls = 3, period = 10):
    func_calls = []
    def decorator(func):
        def wrapper(*args, **kwargs):
            nonlocal func_calls
            current_time = time.time()
            if(len(func_calls) >= calls):
                oldest_call = call_times[0]
                if(current_time - func_calls[0] < period):
                    raise Exception(f"Rate limit exceeded. Please try again in {period - (current_time - func_calls[0])} seconds")
                else:
                    func_calls = []
            func_calls.append(current_time)
            result = func(*args, **kwargs)
            return result
        return wrapper
    return decorator

@rate_limite(calls = 3, period = 10)
def send_sms(message):
    print(f"Sending SMS: {message}")


send_sms("Hello")   # SMS sent: Hello
send_sms("Hello")   # SMS sent: Hello
send_sms("Hello")   # SMS sent: Hello
time.sleep(8)
send_sms("Hello")   # SMS sent: Hello
send_sms("Hello")   # SMS sent: Hello