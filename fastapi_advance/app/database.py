from sqlmodel import create_engine, Session, SQLModel
from contextlib import asynccontextmanager
from typing import Annotated
from fastapi import FastAPI, Depends
from app.config import settings


# engine is created ONCE when the module is imported
# it manages a connection pool — a set of reusable TCP connections to PostgreSQL
# think of it as the "gateway" to your database
# NestJS equivalent: TypeORM DataSource / Prisma Client (singleton)
engine = create_engine(
    settings.DATABASE_URL,
    echo=True, # log the SQL queries _  only for debugging
)

# create_all() reads that registry and runs CREATE TABLE IF NOT EXISTS
# for every table that doesn't exist yet in PostgreSQL
# safe to call multiple times — won't drop or recreate existing tables
# NestJS equivalent: TypeORM synchronize:true or prisma db push
def create_db_and_tables():
   SQLModel.metadata.create_all(engine)
    # reads all classes with table=True that Python has imported
    # runs CREATE TABLE IF NOT EXISTS for each one in PostgreSQL
    # IF NOT EXISTS = safe to call every startup, won't touch existing tables
    # won't drop data, won't recreate, just creates what's missing


# Lifespan — startup and shutdown
# replaces deprecated @app.on_event("startup")
@asynccontextmanager          # makes this function work as a context manager
async def lifespan(app: FastAPI):
    # ── everything BEFORE yield runs on STARTUP ──
    print("✅ Database connected and tables created")

    yield                     # app runs here — handling requests

    # ── everything AFTER yield runs on SHUTDOWN ──
    print("🛑 Database disconnected")
    # engine cleans up its connection pool automatically when process ends
    # you could add engine.dispose() here for explicit cleanup

def get_session():
    with Session(engine) as session:
        # Session is created here — opens a transaction scope
        # "with" ensures session.close() is called no matter what
        # like try/finally — guarantees cleanup

        yield session
        # PAUSES here — your route runs with this session
        # session stays open while route is running
        # after route finishes — resumes here
        # "with" block ends — session closed automatically

    # Why yield and not return?
    # return would close the session BEFORE your route runs
    # yield keeps it open DURING your route, closes AFTER

# type alias — use this in all routes
SessionDep = Annotated[Session, Depends(get_session)]
# This is a type alias — pure Python, not FastAPI-specific
# Instead of writing this in every route:
#   session: Annotated[Session, Depends(get_session)]
# You write:
#   session: SessionDep
#
# Annotated[Session, ...]  → tells your editor/linter: this is a Session object
# Depends(get_session)     → tells FastAPI: call get_session() and inject the result
#
# NestJS equivalent: @InjectRepository(User) in constructor