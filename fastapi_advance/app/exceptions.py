from enum import StrEnum
# StrEnum = each member is both an enum AND a string
# ErrorCode.USER_NOT_FOUND == "USER_NOT_FOUND" → True
# autocompletes in your editor, typo-proof, serializes as plain string in JSON

from dataclasses import dataclass
# dataclass = a class that's just data (no methods needed)
# frozen=True means immutable — once created, can't be changed
# slots=True means faster attribute access and less memory

from datetime import datetime, UTC
# for the timestamp in the error response

import logging
# for logging unhandled exceptions

from fastapi import FastAPI, HTTPException, status
from fastapi.exceptions import RequestValidationError
# RequestValidationError = what FastAPI raises when Pydantic validation fails (422)

from fastapi.encoders import jsonable_encoder
# jsonable_encoder = converts complex objects (like Pydantic validation errors)
# into JSON-serializable dicts — some error objects contain raw Python objects
# that json.dumps would choke on

from sqlalchemy.exc import IntegrityError
# IntegrityError = what Postgres throws when a unique constraint is violated
# this is the race-condition safety net — two concurrent signups with same email

from starlette.requests import Request
from starlette.responses import JSONResponse

logger = logging.getLogger("app.exceptions")


# ── 1. Error codes ──────────────────────────────────────────────────
# these are your public API contract — frontend/mobile switches on these strings
# equivalent to your error-codes.ts in Vigisea

class ErrorCode(StrEnum):

    # generic
    VALIDATION_ERROR = "VALIDATION_ERROR"
    INTERNAL_ERROR = "INTERNAL_ERROR"
    ROUTE_NOT_FOUND = "ROUTE_NOT_FOUND"

    # users
    USER_NOT_FOUND = "USER_NOT_FOUND"
    EMAIL_EXISTS = "EMAIL_EXISTS"
    USERNAME_EXISTS = "USERNAME_EXISTS"
    USER_NOT_ACTIVE = "USER_NOT_ACTIVE"

    # auth
    UNAUTHORIZED = "UNAUTHORIZED"
    INVALID_CREDENTIALS = "INVALID_CREDENTIALS"
    INVALID_TOKEN = "INVALID_TOKEN"
    TOKEN_EXPIRED = "TOKEN_EXPIRED"
    FORBIDDEN = "FORBIDDEN"

    # database
    DB_UNIQUE_CONSTRAINT = "DB_UNIQUE_CONSTRAINT"

# ── 2. Error response ────────────────────────────────────────────────
# maps each node to its HTTP status and deafult message

# dataclass is used to create a class that is just a data container
@dataclass(frozen=True, slots=True)
class ErrorSpec:
    status_code: int
    message: str


ERROR_REGISTRY: dict[ErrorCode, ErrorSpec] = {
    # generic
    ErrorCode.VALIDATION_ERROR: ErrorSpec(422, "Validation failed"),
    ErrorCode.INTERNAL_ERROR: ErrorSpec(500, "Internal server error"),
    ErrorCode.ROUTE_NOT_FOUND: ErrorSpec(404, "Route not found"),

    # users
    ErrorCode.USER_NOT_FOUND: ErrorSpec(404, "User not found"),
    ErrorCode.EMAIL_EXISTS: ErrorSpec(409, "Email already exists"),
    ErrorCode.USERNAME_EXISTS: ErrorSpec(409, "Username already exists"),
    ErrorCode.USER_NOT_ACTIVE: ErrorSpec(403, "User is not active"),

    # auth
    ErrorCode.UNAUTHORIZED: ErrorSpec(401, "Unauthorized"),
    ErrorCode.INVALID_CREDENTIALS: ErrorSpec(401, "Invalid email or password"),
    ErrorCode.INVALID_TOKEN: ErrorSpec(401, "Invalid token"),
    ErrorCode.TOKEN_EXPIRED: ErrorSpec(401, "Token has expired"),
    ErrorCode.FORBIDDEN: ErrorSpec(403, "Forbidden"),

    # database
    ErrorCode.DB_UNIQUE_CONSTRAINT: ErrorSpec(409, "Duplicate value violates unique constraint"),
}

_missing = set(ErrorCode) - set(ERROR_REGISTRY)
if _missing:
    raise RuntimeError(f"ErrorCodes missing from ERROR_REGISTRY: {_missing}")

# ── 3. Custom exception class ──────────────────────────────────────
# services raise this instead of HTTPException
# keeps business logic clean — no HTTP status codes in service files

class AppError(Exception):
    def __init__(self, code: ErrorCode, errors: list|None  = None):
        # look up the status and message from the registry
        spec = ERROR_REGISTRY[code]
        self.code = code
        self.status_code = spec.status_code
        self.message = spec.message
        self.errors = errors
        # pass message to the base exception class
        super().__init__(self.message)

# ── 4. Error response builder ──────────────────────────────────────
# single function that builds the consistent JSON shape
# every handler below calls this — the shape exists in exactly ONE place
def _error_response(request: Request, status_code: int, error_code: str, message: str, errors: list|None = None) -> JSONResponse:
    return JSONResponse(
        status_code=status_code,
        content={
            "error_code": error_code,
            "code": status_code,
            "message": message,
            "errors": errors or [],
            "timestamp": datetime.now(UTC).isoformat(),
            "path": request.url.path,
            # request.state.request_id was set by your middleware
            # getattr with default handles the case where middleware hasn't run yet
            "request_id": getattr(request.state, "request_id", None),
        }
    )

# ── 5. Error handlers ────────────────────────────────────────────────
# each one catches a specific exception type and returns the consistent shape
async def app_error_handler(request: Request, exc: AppError)  :
    # handles: raise AppError(ErrorCode.USER_NOT_FOUND)
    # your services will use this instead of HTTPException
    return _error_response(
        request,
        status_code=exc.status_code,
        error_code=exc.code.value,
        message=exc.message,
        errors=exc.errors,
    )

# this error handler is used to raised by us
async def http_exception_handler(request: Request, exc: HTTPException) -> JSONResponse :
    # handles: FastAPI's built-in 404, 405, and any HTTPException you raise
    # maps common status codes to error codes
    code_map = {
        401: ErrorCode.UNAUTHORIZED,
        403: ErrorCode.FORBIDDEN,
        404: ErrorCode.ROUTE_NOT_FOUND,
    }
    # getting error code from the code_map or defaulting to INTERNAL_ERROR
    error_code = code_map.get(exc.status_code, ErrorCode.INTERNAL_ERROR)

    return _error_response(
        request,
        status_code=exc.status_code,
        error_code=error_code.value,
        message=exc.detail,
    )
# this error handler is used to raised by pydantic validation errors
async def validation_exception_handler(request: Request, exc: RequestValidationError) -> JSONResponse :
    # handles: Pydantic validation failures (422)
    return _error_response(
        request,
        status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        error_code=ErrorCode.VALIDATION_ERROR,
        message="Validation failed",
         # jsonable_encoder ensures nested objects are JSON-serializable
         # exc.errors() returns the list of validation issues
        errors=jsonable_encoder(exc.errors()),
    )


# this error handler is used to raised by postgre for uniqui conatrin for safety net
async def integrity_error_handler(request: Request, exc: IntegrityError) -> JSONResponse :
    logger.warning("IntegrityError: %s | path=%s", str(exc.orig), request.url.path)
    # handles: Postgres unique constraint violations (race condition safety net)
    # this fires when two concurrent requests both pass the pre-check
    # and one INSERT succeeds while the other hits the constraint
    return _error_response(
        request,
        status_code=status.HTTP_409_CONFLICT,
        error_code=ErrorCode.DB_UNIQUE_CONSTRAINT,
        message="A record with this value already exists",
    )


# this error handler is used to hanlde everything else exception
async def generic_exception_handler(request: Request, exc: Exception) -> JSONResponse :
    # handles: anything unhandled — the last resort
    # logs the full traceback for debugging but returns a clean response
    # NEVER leak str(exc) to the client — it could contain SQL, file paths, etc.
    logger.exception("Unhandled exception | path=%s", request.url.path)
    return _error_response(
        request,
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        error_code=ErrorCode.INTERNAL_ERROR,
        message="Internal server error",
    )


# ── 6. Registration function ──────────────────────────────────────
# called from main.py to register all handlers at once
# order doesn't matter — Starlette uses MRO (method resolution order)
# to find the most specific handler for each exception type
def register_exception_handlers(app: FastAPI) -> None:
    app.add_exception_handler(AppError, app_error_handler)
    app.add_exception_handler(HTTPException, http_exception_handler)
    app.add_exception_handler(RequestValidationError, validation_exception_handler)
    app.add_exception_handler(IntegrityError, integrity_error_handler)
    app.add_exception_handler(Exception, generic_exception_handler)


