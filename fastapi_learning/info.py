# NestJS didn't rewrite HTTP from scratch — it sat on Express, which sat on Node's http module. Same layering here: FastAPI sits on Starlette, which sits on uvicorn, which handles the raw network. The philosophy difference: NestJS pushes you toward decorators and classes (Angular-style). FastAPI keeps it function-based and uses type hints instead of decorators for the data layer.


# Browser/Client
#       │  HTTP request
#       ▼
#   uvicorn          ← opens port, speaks HTTP protocol, handles TLS
#       │  ASGI contract (passes scope, receive, send)
#       ▼
#   Starlette        ← routing, middleware, request/response objects  
#       │
#       ▼
#   FastAPI          ← type hint validation, docs, your route function
#       │
#       ▼
#   Your code        ← business logic

# Node.js event loop          Python asyncio (used by uvicorn)
# ─────────────────           ────────────────────────────────
# single thread               single thread (per worker)
# non-blocking I/O            non-blocking I/O
# await fetch(url)            await httpx.get(url)
# Promise resolves → runs CB  coroutine resumes → continues
# handles 1000s connections   handles 1000s connections
# without new threads         without new threads


# ASGI is only the instrcution how the uvcorn should handle the request and response  and talk to scarlett
# the uvcorn is the actual like http moudle in Node js in pyhotn we have uvicorn
# scarlett is the actual like express in Node js in python we have starlette
# 
# async def → runs on the event loop directly
# @app.get("/async-route")
# async def async_route():
#     await asyncio.sleep(1)   # non-blocking, fine
#     return {}

# # def (no async) → FastAPI automatically runs it in a thread pool
# @app.get("/sync-route")
# def sync_route():
#     time.sleep(1)   # blocking, but FastAPI pushes it to threadpool executor
#     return {}       # so it doesn't block the event loop

# Dependency graph — here's the bigger correction
# This is the important one to fix. FastAPI does NOT resolve dependencies at startup. It resolves them per request, at request time. This is different from NestJS.
# NestJS                          FastAPI
# ──────                          ───────
# startup → builds DI container   startup → just registers routes
#         → resolves all deps               no dep resolution yet
#         → singletons created    
#                                 request comes in →
#                                   NOW resolve the dep graph
#                                   call each dependency function
#                                   inject results into your route
#                                   handle request
#                                   deps go out of scope
# So in NestJS, AuthService is created once at boot and reused. In FastAPI, your dependency function runs on every single request (unless you explicitly scope it). Example:
# pythondef get_db():
#     db = SessionLocal()    # new DB connection created every request
#     try:
#         yield db
#     finally:
#         db.close()         # cleaned up after every request

# @app.get("/items/")
# def get_items(db = Depends(get_db)):   # fresh db every time
#     ...
# This is more like NestJS's REQUEST scope than the default singleton scope.
# Fast api will resolve the dependencies for each request, it will not resolve the dependencies at startup.
# there is not circular dependun in Fast api


# # Multiple threads — still one process, GIL exists
# # Good for: I/O bound blocking code (file reads, legacy sync libraries)
# import threading
# thread = threading.Thread(target=some_blocking_function)
# thread.start()

# # Multiple processes — separate Python interpreters, NO GIL
# # Good for: CPU bound work (image processing, ML inference, heavy math)
# import multiprocessing
# process = multiprocessing.Process(target=cpu_heavy_function)
# process.start()

# # In production FastAPI — multiple uvicorn WORKERS (processes)
# uvicorn main:app --workers 4
# # 4 separate processes
# # each has its own event loop
# # each has its own GIL
# # TRUE parallelism at the process level

# CONCURRENCY MODEL
                    
# Single Thread + Coroutines    Multiple Threads      Multiple Processes
# (asyncio / uvicorn)           (threading)           (multiprocessing)
# ─────────────────────         ───────────           ─────────────────
# I/O bound work                I/O bound work        CPU bound work
# non-blocking                  blocking OK            true parallelism
# coroutines / await            GIL still exists      separate memory
# FastAPI's default             thread pool           separate GIL each

#claude --resume 9b3c6fa5-42c9-40a3-84e2-3d9239b59212

# # Use async def when your library supports await
# async def route():
#     result = await some_async_library()

# # Use regular def when your library is blocking/sync
# def route():
#     result = some_sync_library()   # FastAPI handles it safely

# 1. http request arrives
# 2. FastAPI inspect the route function either is is regular def or async def
# 4. If the route function is regular def, FastAPI will run the route function in the thread pool
# 5. The route function returns a response
# 6. FastAPI sends the response back to the client
# if the route function is async def, FastAPI will run the route function in the event loop

# envirnment vraible are those which can be set outside of any program doreclty into the system like 
# in linux we can set the environment variables by using the export command like export NAME=value
# and check by echo $NAME like this that same environemnt vraible can be read by any progream like in pyhton we can read
# like 
# import os
#name = os.getenv("MY_NAME", "World")
# we dont push into git its used for configurations
# There is special env vraible system used to run the program is PATH
# it containes the location of the executables in the system
# so when you type pyhton system look into each directly
# The system will find the python program in /opt/custompython/bin and run it.
# you need to create an virtual envirnment off this
# by change the path varaible from gloabl pyhton interpreater to own own virtual envirnment  whihc has its own python interpreater and libraries
