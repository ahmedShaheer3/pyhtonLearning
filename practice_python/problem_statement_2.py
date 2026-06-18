import time



def rate_limit(calls=3, period=10):
    def decorator(func):
        call_times = []              # tracks timestamps of ALL recent calls

        def wrapper(*args, **kwargs):
            current_time = time.time()

            # Remove calls that are OLDER than the period window
            # Only keep calls within the last "period" seconds
            #new_list = [t for t in call_times if t > 1]  # create filtered list
            #call_times.clear()                             # empty original
            #call_times.extend(new_list)                    # fill with new items
            # if we not use the [:] then it will not modify the original list in place but 
            # create a new list and assign it to the call_times variable
            # we want to modify the original list in place so we use the [:] to modify the original list in place
            call_times[:] = [time for time in call_times if current_time - time < period]
            #              ↑↑ modifies list IN PLACE (nonlocal not needed!)

            # Check if we've hit the limit within the current window
            if len(call_times) >= calls:
                oldest_call = call_times[0]
                wait_time = period - (current_time - oldest_call)
                raise Exception(f"Rate limit exceeded! Try again in {wait_time:.1f}s")

            # Allow the call — record timestamp and run function
            call_times.append(current_time)
            return func(*args, **kwargs)

        return wrapper
    return decorator

@rate_limite(calls = 3, period = 10)
def send_sms(message):
    print(f"Sending SMS: {message}")


send_sms("Hello")   # SMS sent: Hello
send_sms("Hello")   # SMS sent: Hello
send_sms("Hello")   # SMS sent: Hello
time.sleep(10)
send_sms("Hello")   # SMS sent: Hello
send_sms("Hello")   # SMS sent: Hello