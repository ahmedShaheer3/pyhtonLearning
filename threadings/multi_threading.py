
# ============================================
# 2. THREADING — I/O Bound (Concurrent)
# ============================================
# Same downloads but with threads.
# Each thread sends a request and WAITS (I/O).
# During the wait, the thread RELEASES THE GIL.
# Other threads can start their requests too.
# All 3 requests happen at the same time.
import threading
import time
import requests

def download(url, name):
    print(f"Starting the download from {name}")
    response = requests.get(url)
    print(f"Done: {name} {len(response.content)} bytes")

urls = [
    ("https://httpbin.org/delay/2", "File 1"),
    ("https://httpbin.org/delay/2", "File 2"),
    ("https://httpbin.org/delay/2", "File 3"),
]

start_time = time.time()

#Create a thread for each download
threads = []  # empty list to store our thread objects
for url, name in urls:
     # Create a thread object
    thread = threading.Thread(target=download, args=(url, name))
    #                    target = which function to run
    #                    args = tuple of arguments to pass to that function
    #
    # This is like saying: "Thread, your job is to call download(url, name)"
    # But it hasn't started yet — just created

    threads.append(thread) # save it so we can join() later
    thread.start() # start the thread


#Iteration 1:
#  t = Thread(target=download, args=(url1, "File 1"))
#  threads = [t1]
#  t1.start() → download("url1", "File 1") starts in background
#              → sends request → WAITING for response (GIL released)
#
#  Main thread doesn't wait — continues to iteration 2 immediately!

#Iteration 2:
#  t = Thread(target=download, args=(url2, "File 2"))
#  threads = [t1, t2]
#  t2.start() → download("url2", "File 2") starts in background
#              → sends request → WAITING (GIL released)
#
#  Main thread continues to iteration 3!

#Iteration 3:
#  t = Thread(target=download, args=(url3, "File 3"))
#  threads = [t1, t2, t3]
#  t3.start() → download("url3", "File 3") starts in background
#              → sends request → WAITING (GIL released)
#
#  Now: ALL 3 threads are waiting for responses SIMULTANEOUSLY
#       Main thread exits the for loop


# Wait for ALL threads to finish
for thread in threads:
    thread.join()
#t1.join() → main thread WAITS until File 1 download completes
#t2.join() → main thread WAITS until File 2 download completes
#t3.join() → main thread WAITS until File 3 download completes
#
#But since all 3 were downloading SIMULTANEOUSLY,
#by the time t1.join() returns, t2 and t3 might already be done too!

print(f"Time taken: {time.time() - start_time} seconds") # total time is taks 4.4 seconds

#Synchronous (your 14.9s result):
#  Main: download(1) ████████ wait ████████ done
#  Main:                                    download(2) ████████ wait ████████ done
#  Main:                                                                      download(3) ████████ wait ████████ done
#  Total: ~15 seconds

#Threading:
#  Main: create t1, start → create t2, start → create t3, start → join...
#  t1:   download(1) ████ wait ████████████████████ done ✓
#  t2:          download(2) ████ wait ████████████████████ done ✓
#  t3:                download(3) ████ wait ████████████████████ done ✓
#  Total: ~5 seconds (one request time, not three)

# ============================================
# 2. Threading Fails for CPU Work
# ============================================
# CPU-bound = no I/O, no GIL release, threads take turns.
# Threading is USELESS here — same speed or SLOWER.

def cpu_heavy():
    total = 0
    for i in range(50_000_000):   # 50 million — bigger number to make it more cpu heavy
        total += i
    return total

# Sequential — one after another
print("Running SEQUENTIALLY...")
start = time.time()
cpu_heavy()
cpu_heavy()
print(f"Sequential: {time.time() - start:.2f}s")

# Threaded — should be faster? Let's see...
print("\nRunning with THREADS...")
start = time.time()
t1 = threading.Thread(target=cpu_heavy)
t2 = threading.Thread(target=cpu_heavy)
t1.start()
t2.start()
t1.join()
t2.join()
print(f"Threaded: {time.time() - start:.2f}s")


print(__name__)