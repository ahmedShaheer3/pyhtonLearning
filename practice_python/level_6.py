import threading


balance = 1000



def withdraw(amount):
    global balance
    print(f"Trying to withdraw {amount} from balance: {balance}")
    if balance >= amount:
        balance = balance - amount
        print(f"Withdrew {amount} from balance. New balance: {balance}")
        return balance
    return "Insufficient balance"


t1 = threading.Thread(target=withdraw, args=(800,))
t2 = threading.Thread(target=withdraw, args=(800,))

t1.start()
t2.start()
t1.join()
t2.join()

print(f"Final balance: {balance}")
# this will not work correct beacuse same vraible is being sued for both or the thread whihc can creata reace condition
# the correct flow is to use the lock on this object
balance = 1000
lock = threading.Lock()
def withdraw(amount):
    with lock:
        global balance
        print(f"Trying to withdraw {amount} from balance: {balance}")
        if balance >= amount:
            balance = balance - amount
            print(f"Withdrew {amount} from balance. New balance: {balance}")
            return balance
        return "Insufficient balance"


t1 = threading.Thread(target=withdraw, args=(800,))
t2 = threading.Thread(target=withdraw, args=(800,))

t1.start()
t2.start()
t1.join()
t2.join()

#Explain in 3 sentences:

#Why threading helps for I/O-bound but not CPU-bound work
#What multiprocessing does differently
#When you'd use asyncio instead of threading

# threading only work for I/O-bound work because it can release the GIL and other threads can start their work
# on the other hand CPUbound work block the thread and other threads can't start their work it doe snot depends uypron the gil lock
# for this solution we can use multi processing tp solve this problem we can creat another process whihc has its own gil locl and own interpreter 
# it  run on another core of the cpu and it can run in parallel and it can solve the problem of the race condition

# we use the asyncio when we have a lot of I/O-bound work and we want to run it in parallel and we want to avoid the overhead of the threading and the multiprocessing
# asyncio si best soultion it run on sungle threading with an event loop and it can run it in parallel and it can solve the problem of the race condition
