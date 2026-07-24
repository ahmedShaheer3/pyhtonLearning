from fastapi import FastAPI
from app.database import lifespan
from app.users import models
from app.middleware import RequestMiddleware
from app.users.router import user_router
from app.auth.router import auth_router
import logging
from app.logger import RequestContextFilter
from app.exceptions import register_exception_handlers
from fastapi.middleware.cors import CORSMiddleware
# import all models here so SQLModel.metadata knows about them
# before create_db_and_tables() runs on startup
# from app.users import models  ← add this after you create models.py

app = FastAPI(
    title="FastAPI Advance",
    description="A FastAPI application",
    version="1.0.0",
    lifespan=lifespan
)
# adding cors middleware to the app
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",      # React dev server
        "http://localhost:5173",      # Vite dev server
        # add your production frontend domains here later
        # "https://app.yourdomain.com",
    ],
    allow_credentials=True,           # allows cookies/auth headers
    allow_methods=["GET", "POST", "PUT", "PATCH", "DELETE"],
    allow_headers=["*"],              # allows Authorization header etc.
    max_age=86400,                    # cache preflight for 24 hours (same as your Vigisea)
)
# adding request middleware to the app
# for logging as well as request id tracking
app.add_middleware(RequestMiddleware)

# set up logging format with the context fields
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | request_id=%(request_id)s | user_id=%(user_id)s | ip=%(client_ip)s | %(message)s",
)

# attach the filter to the root logger — every logger in the app inherits it
logging.getLogger().addFilter(RequestContextFilter())

# this ensures EVERY log record gets the context fields injected
# even records from third-party libraries like SQLAlchemy
for handler in logging.getLogger().handlers:
    handler.addFilter(RequestContextFilter())

register_exception_handlers(app)

# include the user router in the app
app.include_router(user_router, prefix="/api/v1",)
app.include_router(auth_router, prefix="/api/v1",)

@app.get("/")
async def read_root():
    return {"message": "Hello, World!"}