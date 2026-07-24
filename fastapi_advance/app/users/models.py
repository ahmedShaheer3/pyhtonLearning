from sqlmodel import Field, SQLModel
from uuid import UUID, uuid4
from datetime import datetime, UTC
from sqlalchemy import DateTime

# these are the schema for the database
class User(SQLModel, table=True):
    __tablename__ = "users"


    id: UUID = Field(default_factory=uuid4, primary_key=True)
    username:str  =Field(unique=True, index=True)
    email: str = Field(unique=True, index=True)
    first_name: str 
    last_name: str | None = Field(default=None)
    role: str = Field(default="user")
    hashed_password: str
    is_active: bool = Field(default=True)
            # lambda = a tiny nameless function. default_factory needs something CALLABLE
        # that runs later, at insert time. datetime.now(UTC) alone would run ONCE at
        # import and stamp every row with the same moment. datetime.now by itself is
        # callable but we can't hand it the UTC argument — so we wrap it in a lambda.
    created_at: datetime = Field(default_factory=lambda: datetime.now(UTC), nullable=False,
    # this will make it not to srip the time zone when saving the datetime in  this coulumn
    sa_type=DateTime(timezone=True)
            # tells SQLAlchemy: make this column TIMESTAMPTZ in Postgres,
        # so the +00:00 survives the round-trip and reads come back AWARE
    
    )
    updated_at: datetime = Field(
        default_factory=lambda: datetime.now(UTC),      # stamped once at INSERT...
        sa_type=DateTime(timezone=True),
        sa_column_kwargs={"onupdate": lambda: datetime.now(UTC)},
        # onupdate = a SQLAlchemy column hook: every time an UPDATE statement runs
        # for this row, re-stamp the column automatically. This is why service.py
        # never has to mention updated_at — the DB layer owns it.
    )
    timezone: str = Field(default="UTC")