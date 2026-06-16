import threading

# ============================================
# THREADING LOCK — Fixing the Race Condition
# ============================================
# Lock ensures all 3 steps (READ → ADD → WRITE) complete as ONE unit
# No thread can enter the locked block while another thread is inside it
#
# "with lock:" is a context manager:
#   - Automatically ACQUIRES the lock when entering the block
#   - Automatically RELEASES the lock when exiting the block
#   - Even if an exception occurs — lock is always released
#
# When Thread 1 holds the lock:
#   Thread 1: LOCK ACQUIRED → READ → ADD → WRITE → LOCK RELEASED
#   Thread 2: wants to enter → WAITS (blocked by lock)
#
# When Thread 1 releases:
#   Thread 2: LOCK ACQUIRED → READ (fresh value!) → ADD → WRITE → LOCK RELEASED
#
# Even if the 5ms GIL timer fires during the locked section,
# the other thread CANNOT enter the "with lock:" block
# It has to wait until the lock is released
# ============================================

counter = 0
lock = threading.Lock() # this is thread lock object

def increment_unsafe():
    global counter
    for _ in range(1_000_000):
        with lock:            # acquires lock — other threads WAIT here
            counter += 1      # all 3 steps (READ → ADD → WRITE) run uninterrupted
                              # lock auto-releases after this block


t1 = threading.Thread(target=increment_unsafe)
t2 = threading.Thread(target=increment_unsafe)

t1.start()
t2.start()
t1.join()
t2.join()

print(f"Expected: 2,000,000")
print(f"Got:      {counter}")
print(f"Lost:     {2_000_000 - counter} increments")
print(f"With lock — always 2,000,000! No race condition!")