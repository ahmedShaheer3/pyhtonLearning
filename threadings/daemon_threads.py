import threading
import time


# def background_task():
#     while True:
#         print("Background task is running")
#         time.sleep(5)


# thread =  threading.Thread(target=background_task)
# thread.start()
# thread.join() # this tell main thread to wait untile this thread is finished
# The join() told the main thread "wait until this thread finishes" — but the thread has while True so it NEVER finishes. So print("Main thread finished!") never printed.
# print("Main thread finished!")
# Program NEVER exits — background thread keeps running forever!
# You have to Ctrl+C to kill it
# to fix this we can make the thread a daemon thread
# like this:
# thread = threading.Thread(target=background_task, daemon=True)
#thread.start()
# Program exits immediately!
# Daemon thread dies automatically with the main thread

# DAEMON (daemon=True):
#   Background monitoring/logging
#   Cache refresh in background
#   Heartbeat signals
#   Health checks
#   Any task that SUPPORTS the main program
#   → dies when main program dies, that's OK

# NON-DAEMON (daemon=False, default):
#   Saving data to database
#   Writing files
#   Sending emails
#   Any task that MUST complete
#   → main program waits for it to finish

# Real world rule:
#   "If losing this task is OK → daemon"
#   "If losing this task causes data loss → non-daemon"



# ============================================
# NON-DAEMON thread (default)
# ============================================
# Keeps program alive until it finishes
# Main thread waits for it

def non_daemon_task():
    print("  Non-daemon: started")
    time.sleep(5)
    print("  Non-daemon: finished after 5s")

# ============================================
# DAEMON thread
# ============================================
# Dies automatically when main thread exits
# Program doesn't wait for it

def daemon_task():
    print("  Daemon: started")
    while True:
        print("  Daemon: still running...")
        time.sleep(1)
    # this line NEVER reached
    # daemon dies when main thread exits

# ============================================
# Example 1 — NON-DAEMON (default)
# ============================================
print("Example 1: NON-DAEMON thread")
print("Program will wait for thread to finish\n")

t = threading.Thread(target=non_daemon_task)
# daemon=False is DEFAULT — you don't need to specify
t.start()

print("Main thread: doing other work...")
time.sleep(1)
print("Main thread: finished!")
print("Waiting for non-daemon thread...")
# Program stays alive until non-daemon thread finishes
t.join()
print("Non-daemon thread done — program exits\n")

# ============================================
# Example 2 — DAEMON thread
# ============================================
print("Example 2: DAEMON thread")
print("Program will NOT wait for daemon thread\n")

t = threading.Thread(target=daemon_task, daemon=True)
t.start()

print("Main thread: doing work...")
time.sleep(3)   # main thread works for 3 seconds
print("Main thread: finished!")
print("Daemon thread dies automatically — program exits!")
# daemon thread is KILLED here automatically

# ============================================
# Real World Use Case — Background Logger
# ============================================
print("\nReal World: Background system logger")

def system_logger():
    """Logs system health every second in background"""
    count = 0
    while True:
        count += 1
        print(f"  [Logger] System health check #{count} — OK")
        time.sleep(1)

def process_orders():
    """Main work — processing orders"""
    orders = ["Order 1", "Order 2", "Order 3"]
    for order in orders:
        print(f"  [Main] Processing {order}...")
        time.sleep(1.5)
        print(f"  [Main] {order} done!")

# Start logger as daemon — runs in background
logger = threading.Thread(target=system_logger, daemon=True)
logger.start()

# Main work — program exits when this finishes
process_orders()

print("\nAll orders processed — program exits!")
print("Logger daemon thread dies automatically")

# Non-Daemon (Example 1):
# Non-daemon: started          ← thread started
# Main thread: finished!        ← main finished BUT waited
# Non-daemon: finished after 5s ← thread finished THEN program exited
# Main thread printed "finished" but program stayed alive until the non-daemon thread completed. Program waited for the thread.

# Daemon (Example 2):
# Daemon: still running...     ← daemon running
# Main thread: finished!        ← main finished
# Daemon thread dies!           ← daemon KILLED immediately
# Main thread finished → daemon died instantly. Program didn't wait.

# FastAPI app starts:
#   → daemon thread starts logging/monitoring in background
#   → main event loop handles requests
#   → if app crashes or exits → daemon dies automatically
#   → no zombie threads left behind

# Examples in real apps:
#   Background health checker   → daemon ✅
#   Cache refresh every 5min    → daemon ✅
#   Log writer                  → daemon ✅
#   Saving user data to DB      → non-daemon ✅ (must complete!)
#   Sending confirmation email  → non-daemon ✅ (must complete!)

# daemon=True:
#   ✅ Dies automatically with main thread
#   ✅ No need to join()
#   ✅ Perfect for background tasks
#   ❌ May be killed mid-operation
#   Use for: logging, monitoring, cache refresh

# daemon=False (default):
#   ✅ Guaranteed to complete
#   ✅ Main thread waits
#   ❌ Can keep program alive forever if stuck
#   Use for: saving data, sending emails, critical tasks