import aiohttp
import asyncio
import time
import requests

# ============================================
# PROBLEM — requests library BLOCKS event loop
# ============================================
# requests.get() is synchronous — blocks the thread
# Even inside async function, it freezes everything
# Like calling time.sleep() inside async


async def fetch_sync(url, name):
    print(f"Starting sync fetch from {url} as {name}")
    response = requests.get(url) # this will block the thread
    print(f"Done: {name} {len(response.content)} bytes")


async def main_sync():
    print("Starting main...")
    start = time.time()
    await asyncio.gather(
        fetch_sync("https://httpbin.org/delay/2", "File 1"),
        fetch_sync("https://httpbin.org/delay/2", "File 2"),
        fetch_sync("https://httpbin.org/delay/2", "File 3"),
    )
    print(f"Time taken: {time.time() - start} seconds")


# ============================================
# SOLUTION — aiohttp SUSPENDS coroutine
# ============================================
# aiohttp.ClientSession is the async version of requests
# await session.get() suspends the coroutine
# event loop runs other coroutines while waiting


async def fetch_async(session, url, name):
    print(f"  Starting: {name}")
    # we use with statement to avoiad the try catch also to manuly close the connection 
    # to avoid the resource leak
    # async with — auto closes session even if exception occurs
    # async with aiohttp.ClientSession() as session:
    #     response = await session.get(url)
    # # session.close() called automatically her
    # Without async with — manual cleanup
    # session = aiohttp.ClientSession()
    # try:
    #     response = await session.get(url)
    # finally:
    #     await session.close()  # must remember this!
    async with session.get(url) as response:   # suspends here  # opens HTTP connection
        content = await response.read()         # suspends here    # reads the body
        print(f"  Done: {name} — {len(content)} bytes")
        # response connection closed automatically
# session closed automatically

async def main_async():
    print("Starting main...")
    start = time.time()
    async with aiohttp.ClientSession() as session: # opens HTTP session
        await asyncio.gather(
            fetch_async(session, "https://httpbin.org/delay/2", "File 1"),
            fetch_async(session, "https://httpbin.org/delay/2", "File 2"),
            fetch_async(session, "https://httpbin.org/delay/2", "File 3"),
        )
    print(f"Time taken: {time.time() - start} seconds")



# Run both and compare
asyncio.run(main_sync())
asyncio.run(main_async())