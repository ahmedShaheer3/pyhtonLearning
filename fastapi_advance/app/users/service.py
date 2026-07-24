from sqlmodel import Session, select
from fastapi import HTTPException, status
from app.exceptions import AppError, ErrorCode
from pwdlib import PasswordHash
from uuid import UUID
import logging
from app.users.models import User
from app.users.schemas import UserCreate, UserUpdate



# ── password utilities ──────────────────────────────────────────────

# created ONCE at import time and reused forever
# "recommended" = Argon2id with safe defaults (memory cost, time cost, parallelism)
password_hash = PasswordHash.recommended()

# named logger for this module — all log lines tagged "app.users.service"
# the RequestContextFilter auto-injects requestId, userId, ip
# so you never need to pass them manually
logger = logging.getLogger("app.users.service")


def hash_password(password: str) -> str:
    # turns "secret123" into "$argon2id$v=19$m=65536,t=3,p=4$..."
    # one-way: cannot be reversed back to "secret123"
    # NEVER log the password — anyone with log access would see it in plaintext
    return password_hash.hash(password)


def verify_password(plain: str, hashed: str) -> bool:
    # hashes `plain` using the salt baked into `hashed`, then compares
    # returns True if they match, False if not
    # used by auth/service.py login flow to check credentials
    # NEVER log the password here either
    return password_hash.verify(plain, hashed)


# ── CRUD functions ──────────────────────────────────────────────────

def create_user(session: Session, user: UserCreate) -> User:
    # log the action — email is safe to log (it's not a secret)
    # requestId and userId are injected automatically by the filter
    logger.info("Creating user with email: %s", user.email)

    # ── friendly duplicate checks ──
    # these give clean 409 errors instead of ugly Postgres IntegrityError 500s
    # the DB unique constraint is still the safety net for race conditions
    if session.exec(select(User).where(User.email == user.email)).first():
        logger.warning("Duplicate email attempted: %s", user.email)
        raise AppError(ErrorCode.EMAIL_EXISTS)

    if session.exec(select(User).where(User.username == user.username)).first():
        logger.warning("Duplicate username attempted: %s", user.username)
        raise AppError(ErrorCode.USERNAME_EXISTS)

    # convert Pydantic model (UserCreate) → SQLModel table object (User)
    # update={} swaps "password" for "hashed_password" in one step
    # UserCreate.password gets dropped (User doesn't have that field)
    # hashed_password gets injected into the User object
    user = User.model_validate(user, update={"hashed_password": hash_password(user.password)})

    session.add(user)       # stage the INSERT — no SQL yet
    session.commit()        # run the INSERT, transaction commits
    session.refresh(user)   # re-read the row so id/created_at/updated_at are populated

    logger.info("User created successfully: %s", user.id)
    return user


def get_user_by_id(session: Session, user_id: UUID) -> User:
    # session.get() = lookup by primary key — fastest possible query
    user = session.get(User, user_id)

    if not user:
        logger.warning("User not found: %s", user_id)
        raise AppError(ErrorCode.USER_NOT_FOUND)

    return user


def get_user_by_email(session: Session, email: str) -> User | None:
    # returns None instead of raising — ON PURPOSE
    # auth/service.py login needs None so it can return a generic
    # "invalid email or password" for BOTH wrong-email and wrong-password
    # if we raised 404 here, the attacker would know the email doesn't exist
    return session.exec(select(User).where(User.email == email)).first()


def get_all_users(session: Session, skip: int = 0, limit: int = 10) -> list[User]:
    # log pagination params for debugging — helps trace "why did page 5 return empty?"
    logger.info("Fetching users | skip=%s | limit=%s", skip, limit)

    # .offset(skip) = skip N rows (page 2 with limit=10 means skip=10)
    # .limit(limit) = return at most N rows
    # .all() = materialize all matching rows into a sequence
    # list() wraps it in a plain Python list to match the return type hint
    return list(session.exec(select(User).offset(skip).limit(limit)).all())


def update_user(session: Session, user_id: UUID, update_user: UserUpdate) -> User:
    logger.info("Updating user: %s", user_id)

    # reuse get_user_by_id — raises 404 for us if user doesn't exist
    user = get_user_by_id(session, user_id)

    # exclude_unset=True = only fields the client ACTUALLY sent
    # PATCH {"first_name": "Ali"} → {"first_name": "Ali"}
    # without it: {"email": None, "first_name": "Ali", ...} — overwrites everything with None
    updates = update_user.model_dump(exclude_unset=True)

    # ── duplicate checks for email and username ──
    # != user.email check prevents false positives when updating your OWN profile
    # without changing the email (it would find yourself and say "already in use")
    if "email" in updates and updates["email"] != user.email:
        if session.exec(select(User).where(User.email == updates["email"])).first():
            raise AppError(ErrorCode.EMAIL_EXISTS)

    if "username" in updates and updates["username"] != user.username:
        if session.exec(select(User).where(User.username == updates["username"])).first():
            raise AppError(ErrorCode.USERNAME_EXISTS)

    # if a new password was sent, hash it before it touches the DB
    if "password" in updates:
        # pop() removes "password" from dict AND returns its value
        # we replace it with "hashed_password" — the actual DB column name
        updates["hashed_password"] = hash_password(updates.pop("password"))

    # apply the updates dict onto the User object
    # only the fields in the dict get changed — everything else stays untouched
    user.sqlmodel_update(updates)

    session.add(user)       # stage the UPDATE
    session.commit()        # run it — onupdate hook auto-stamps updated_at
    session.refresh(user)   # re-read the fresh row

    logger.info("User updated successfully: %s", user_id)
    return user


def delete_user(session: Session, user_id: UUID) -> None:
    logger.info("Deleting user: %s", user_id)

    # reuse get_user_by_id — raises 404 if user doesn't exist
    user = get_user_by_id(session, user_id)

    session.delete(user)    # stage the DELETE
    session.commit()        # run it — row is gone from Postgres

    logger.info("User deleted successfully: %s", user_id)
    # returns None — router sends 204 No Content (empty body)