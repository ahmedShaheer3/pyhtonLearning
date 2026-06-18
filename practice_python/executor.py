import asyncio
import time
import requests
from concurrent.futures import ThreadPoolExecutor
#
# You'll face this problem in real life — you have an async FastAPI 
# app but need to use a sync library that has no async version:

# import requests      # sync HTTP (no await)
# import pandas        # sync data processing
# import some_old_lib  # legacy library, sync only

# # If you call them inside async code:
# async def my_route():
#     data = requests.get(url)   # ❌ BLOCKS event loop!
#     df = pandas.read_csv(file) # ❌ BLOCKS event loop!

# there is asolution in run_in_executor() method which runs the sync code in a thread pool
# async def my_route():
#     loop = asyncio.get_event_loop()
#     data = await loop.run_in_executor(None, requests.get, url)
#     # ↑ runs requests.get in a thread
#     # ↑ event loop is FREE while thread waits
#     # ↑ "None" means use default thread pool

# ============================================
# PROBLEM — sync function blocks event loop
# ============================================
def sync_fetch(url, name):
    """Regular sync function — can't use await inside"""
    print(f"  Fetching {name}...")
    response = requests.get(url)
    print(f"  Done {name} — {len(response.content)} bytes")
    return len(response.content)

async def bad_approach():
    """Calling sync function directly — BLOCKS event loop"""
    print("BAD — calling sync directly inside async:")
    start = time.time()

    # Even inside gather, sync functions block sequentially
    await asyncio.gather(
        asyncio.to_thread(sync_fetch, "https://httpbin.org/delay/2", "File 1"),
        asyncio.to_thread(sync_fetch, "https://httpbin.org/delay/2", "File 2"),
        asyncio.to_thread(sync_fetch, "https://httpbin.org/delay/2", "File 3"),
    )
    print(f"  Total: {time.time() - start:.2f}s\n")

# ============================================
# SOLUTION 1 — run_in_executor (Python 3.8)
# ============================================
async def good_approach_executor():
    """run_in_executor — runs sync in thread, event loop stays free"""
    print("GOOD — run_in_executor:")
    start = time.time()
    loop = asyncio.get_event_loop()

    # Run ALL three sync functions in thread pool simultaneously
    results = await asyncio.gather(
        loop.run_in_executor(None, sync_fetch, "https://httpbin.org/delay/2", "File 1"),
        loop.run_in_executor(None, sync_fetch, "https://httpbin.org/delay/2", "File 2"),
        loop.run_in_executor(None, sync_fetch, "https://httpbin.org/delay/2", "File 3"),
    )
    print(f"  Results: {results}")
    print(f"  Total: {time.time() - start:.2f}s\n")

# ============================================
# SOLUTION 2 — asyncio.to_thread (Python 3.9+)
# ============================================
# Cleaner syntax — same concept as run_in_executor
async def good_approach_to_thread():
    """asyncio.to_thread — modern cleaner syntax"""
    print("GOOD — asyncio.to_thread (modern way):")
    start = time.time()

    results = await asyncio.gather(
        asyncio.to_thread(sync_fetch, "https://httpbin.org/delay/2", "File 1"),
        asyncio.to_thread(sync_fetch, "https://httpbin.org/delay/2", "File 2"),
        asyncio.to_thread(sync_fetch, "https://httpbin.org/delay/2", "File 3"),
    )
    print(f"  Results: {results}")
    print(f"  Total: {time.time() - start:.2f}s\n")

# ============================================
# SOLUTION 3 — Custom thread pool
# ============================================
# Control HOW MANY threads are used
async def good_approach_custom_pool():
    """Custom ThreadPoolExecutor — control thread count"""
    print("GOOD — Custom thread pool (max 2 threads):")
    start = time.time()

    # max_workers=2 means only 2 threads at a time
    with ThreadPoolExecutor(max_workers=2) as pool:
        loop = asyncio.get_event_loop()
        results = await asyncio.gather(
            loop.run_in_executor(pool, sync_fetch, "https://httpbin.org/delay/2", "File 1"),
            loop.run_in_executor(pool, sync_fetch, "https://httpbin.org/delay/2", "File 2"),
            loop.run_in_executor(pool, sync_fetch, "https://httpbin.org/delay/2", "File 3"),
        )
    print(f"  Results: {results}")
    print(f"  Total: {time.time() - start:.2f}s\n")


async def main():
    await bad_approach()
    await good_approach_executor()
    await good_approach_to_thread()
    await good_approach_custom_pool()

asyncio.run(main())