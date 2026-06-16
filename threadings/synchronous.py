# ============================================
# 1. SYNCHRONOUS — Default Python (Blocking)
# ============================================
# This is how Python works by default.
# Each request BLOCKS the entire program.
# Nothing else can run until the current request finishes.
# This is the PROBLEM that threading and asyncio solve
#This is default Python — no threads, no async, just pure blocking. Each requests.get() freezes the entire program for 2 seconds. Nothing else can run until it finishes.
# the fix is using threading model of concurrency


import requests
import time


def download(url,name):
  print(f"Starting download from {name}")
  response = requests.get(url)
  print(f"Done: {name} {len(response.content)} bytes")

urls = [
    ("https://httpbin.org/delay/2", "File 1"),
    ("https://httpbin.org/delay/2", "File 2"),
    ("https://httpbin.org/delay/2", "File 3"),
]

start_time = time.time()


for url, name in urls:
  download(url, name)


print(f"Time taken: {time.time() - start_time} seconds") # it will tak around 14 seconbds