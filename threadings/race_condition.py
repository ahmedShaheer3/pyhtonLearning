import threading

# ============================================
# RACE CONDITION — Why GIL Doesn't Fully Protect You
# ============================================
# The GIL (Global Interpreter Lock) only protects ONE bytecode instruction at a time
# But counter += 1 compiles to THREE bytecode instructions:
#   1. READ   counter from memory
#   2. ADD    1 to the value  
#   3. WRITE  result back to memory
#
# The GIL FORCES a thread switch every 5ms (sys.getswitchinterval())
# even for CPU-bound work — it doesn't let one thread hold GIL forever
#
# The switch can happen between ANY of these 3 steps:
#   - After READ  → next thread reads STALE value ❌
#   - After ADD   → next thread reads STALE value ❌  
#   - After WRITE → next thread reads FRESH value ✅
#
# We have NO control over when the 5ms timer fires
# So some switches land at the WRONG moment = lost increments
#
# Example of a bad switch:
#   Thread 1: READ counter (100) → GIL FORCES SWITCH HERE
#   Thread 2: READ counter (100) → ADD (101) → WRITE (101)
#   Thread 1: ADD (101) → WRITE (101)  ← used OLD value 100!
#   Result: 101 instead of 102 — one increment LOST
# ============================================

counter = 0

def increment_unsafe():
    global counter
    for _ in range(1_000_000):
        counter += 1  # NOT atomic! 3 bytecode steps, GIL can switch between them

t1 = threading.Thread(target=increment_unsafe)
t2 = threading.Thread(target=increment_unsafe)

t1.start()
t2.start()
t1.join()
t2.join()

print(f"Expected: 2,000,000")
print(f"Got:      {counter}")
print(f"Lost:     {2_000_000 - counter} increments due to race condition!")