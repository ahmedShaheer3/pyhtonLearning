import asyncio
import time

# ============================================
# BLOCKING — time.sleep (regular Python)
# ============================================
# time.sleep BLOCKS the entire event loop
# Nothing else can run while sleeping
# Same as synchronous code

# Your program has ONE thread:
#   ┌─────────────────────────────────┐
#   │  Main Thread                     │
#   │  ┌───────────────────────────┐  │
#   │  │  Event Loop               │  │
#   │  │  ┌─────────────────────┐  │  │
#   │  │  │  Coroutine 1        │  │  │
#   │  │  │  time.sleep(2) ← FREEZES ENTIRE THREAD │
#   │  │  │  event loop frozen  │  │  │
#   │  │  │  coroutine 2 can't run   │  │
#   │  │  └─────────────────────┘  │  │
#   │  └───────────────────────────┘  │
#   └─────────────────────────────────┘

# BLOCKING — time.sleep freezes the event loop
async def brew_chai_blocking(name):
    print(f"Brewing {name} chai...")
    time.sleep(2) # ❌ BLOCKS everything — event loop frozen
      # tells OS: "freeze this thread for 2 seconds"
                         # entire thread is frozen
                         # event loop runs ON this thread
                         # so event loop is ALSO frozen
                         # NO other coroutines can run
    print(f"Brewed {name} chai!")


    # NON-BLOCKING — await suspends the coroutine only
#     Your program has ONE thread:
#   ┌─────────────────────────────────┐
#   │  Main Thread                     │
#   │  ┌───────────────────────────┐  │
#   │  │  Event Loop               │  │
#   │  │  ┌──────────┐             │  │
#   │  │  │Coroutine1│ SUSPENDED   │  │
#   │  │  └──────────┘             │  │
#   │  │  ┌──────────┐             │  │
#   │  │  │Coroutine2│ RUNNING  ←  │  │
#   │  │  └──────────┘             │  │
#   │  │  ┌──────────┐             │  │
#   │  │  │Coroutine3│ SUSPENDED   │  │
#   │  │  └──────────┘             │  │
#   │  └───────────────────────────┘  │
#   └─────────────────────────────────┘
#   Thread is FREE, event loop manages everything
async def brew_async(name):
    print(f"  Starting {name}...")
    await asyncio.sleep(2)     # ✅ suspends THIS coroutine only
     # tells event loop: "wake me up in 2 seconds"
                              # THIS coroutine suspends
                              # thread is NOT frozen
                              # event loop is FREE to run other coroutines
    print(f"  {name} ready!")  # resumes here when don

async def main():
    print("Starting main...")
    start = time.time()
    await asyncio.gather(
        brew_chai_blocking("Masala"),
        brew_chai_blocking("Ginger"),
        brew_chai_blocking("Kashmiri"),
    )
    print(f"Time taken: {time.time() - start} seconds")

    print("NON-BLOCKING (asyncio.sleep):")
    start = time.time()
    await asyncio.gather(
    brew_async("Masala"),    # coroutine 1 — CREATED
    brew_async("Ginger"),    # coroutine 2 — CREATED
    brew_async("Kashmiri"),  # coroutine 3 — CREATED
    )
    print(f"Total: {time.time() - start:.2f}s")


asyncio.run(main())