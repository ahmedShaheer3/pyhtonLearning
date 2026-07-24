import os
from dotenv import load_dotenv
load_dotenv()
from fastapi import (
    FastAPI, HTTPException, Query, Body, Cookie,
    Header, Path, status, Request, Depends, APIRouter
)
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from fastapi.exceptions import RequestValidationError
from fastapi.staticfiles import StaticFiles
from enum import Enum
from typing import Annotated, List, Literal
from pydantic import BaseModel, field_validator, Field, HttpUrl
from uuid import UUID, uuid4

################################
# App metadata & tags
# — tags group routes in /docs, like NestJS @ApiTags()
################################
tags_metadata = [
    {"name": "general",      "description": "Root and general routes"},
    {"name": "users",        "description": "User CRUD operations"},
    {"name": "items",        "description": "Item operations"},
    {"name": "products",     "description": "Product filtering and validation"},
    {"name": "comments",     "description": "Comments, likes, reactions"},
    {"name": "auth",         "description": "Authentication and authorization"},
    {"name": "admin",        "description": "Admin-only routes (API key required)"},
    {"name": "exceptions",   "description": "Exception handling examples"},
]

################################
# App instance
# Bug fixed: previously app was created TWICE — once at top (plain) and once below
# with metadata. The second creation silently replaced the first, but all middleware
# and routes added to the first instance were lost.
# Fix: create ONE app instance with all config upfront.
################################
app = FastAPI(
    title="FastAPI Learning Project",
    description="""
A learning project covering FastAPI fundamentals.

## Topics covered
- Path & query parameters
- Request body with Pydantic
- Dependency injection
- Exception handling
- Authentication with JWT
- Middleware
""",
    version="1.0.0",
    contact={"name": "Your Name", "email": "you@example.com"},
    license_info={"name": "MIT"},
    openapi_tags=tags_metadata,
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json",
)

################################
# CORS Middleware
# Bug fixed: allow_credentials=True with allow_origins=["*"] is not allowed by browsers
# When using credentials, origins must be explicit, not wildcard.
# For development with no credentials, wildcard is fine.
# For production: replace "*" with your actual frontend URL.
################################
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],           # change to ["http://localhost:3000"] in production
    allow_credentials=False,       # set True only when allow_origins is NOT ["*"]
    allow_methods=["*"],
    allow_headers=["*"],
)

################################
# Request timing middleware
# Runs on every request — adds X-Process-Time header to every response
################################
import time

@app.middleware("http")
async def add_timing_header(request: Request, call_next):
    start = time.time()
    response = await call_next(request)
    duration = time.time() - start
    response.headers["X-Process-Time"] = str(round(duration, 4))
    return response

################################
# Global validation error handler
# Overrides FastAPI's default 422 format for a consistent error shape
################################
@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    return JSONResponse(
        status_code=422,
        content={
            "error": "Validation failed",
            "details": exc.errors(),   # list of field-level errors with location
            "body": exc.body           # what the client actually sent
        }
    )

################################
# Fake database — replace with real DB + SQLAlchemy later
################################
fake_items_db = [{"item_name": "Foo"}, {"item_name": "Bar"}, {"item_name": "Baz"}]


################################
# Enums
################################
class ModelName(str, Enum):
    alexnet = "alexnet"
    resnet  = "resnet"
    lenet   = "lenet"

################################
# Pydantic models
################################

# ── User models ──────────────────────────────────────────────────────────────

class User(BaseModel):
    first_name:   str   = Field(default="John", title="The first name of the user")
    last_name:    str | None = Field(default=None, title="The last name of the user")
    email:        str
    phone_number: str | None = None
    description:  str | None = None
    user_balance: float

    @field_validator("user_balance")
    @classmethod
    def validate_user_balance(cls, v):
        if v < 0:
            raise ValueError("User balance cannot be negative")
        return v


class BaseUser(BaseModel):
    """Shared user fields — used as the public-facing response model."""
    username:  str
    email:     str
    full_name: str | None = None


class UserIn(BaseUser):
    """Request model — includes password (never returned to client)."""
    password: str


class UserOut(BaseUser):
    """Response model — no password field."""
    pass


class UserInDb(BaseUser):
    """DB model — stores hashed password, never plain password."""
    hash_password: str


# ── Item models ───────────────────────────────────────────────────────────────

class Image(BaseModel):
    url:       HttpUrl                   # validates http/https URL automatically
    name:      str
    meta_data: dict[str, str] = Field(
        default_factory=dict,
        description="Metadata key-value pairs for the image",
        json_schema_extra={"example": {"width": "800", "height": "600"}}
    )


class Item(BaseModel):
    # default_factory=uuid4 — generates a NEW UUID per instance
    # default=uuid4() would give every item the SAME uuid (generated once at class load)
    item_id:     UUID = Field(default_factory=uuid4, title="The ID of the item")
    name:        str
    description: str | None = None
    price:       float
    tax:         float | None = None
    tags:        List[str]  = Field(default_factory=list)
    tags_set:    set[str]   = Field(default_factory=set)
    image:       Image | None = None   # nested model — Pydantic validates recursively


# ── Filter / pagination models ────────────────────────────────────────────────

class FilterParams(BaseModel):
    model_config = {"extra": "forbid"}  # reject unknown query params — catches typos

    limit:    int     = Field(default=10, ge=1, le=100)
    order_by: Literal["created_at", "updated_at"] = Field(default="created_at")
    skip:     int     = Field(default=0, ge=0)
    tags:     List[str]  = Field(default_factory=list)
    tags_set: set[str]   = Field(default_factory=set)


# ── Cookie / header models ────────────────────────────────────────────────────

class Cookies(BaseModel):
    model_config = {"extra": "forbid"}
    session_id:       str
    facebook_tracker: str | None = None
    google_tracker:   str | None = None


class CommonHeaders(BaseModel):
    # extra="ignore" for headers — real requests always have extra headers
    # from browsers, proxies etc. "forbid" would reject every real request.
    model_config = {"extra": "ignore"}
    host:              str
    save_data:         bool
    if_modified_since: str | None = None
    traceparent:       str | None = None
    x_tag:             list[str] = Field(default_factory=list)
    authorization:     str | None = None


# ── Auth models ───────────────────────────────────────────────────────────────

class Token(BaseModel):
    access_token:  str
    token_type:    str
    refresh_token: str


class TokenData(BaseModel):
    username: str | None = None


class User_data(BaseModel):
    """Public user info — returned to client after auth."""
    username:  str
    email:     str
    full_name: str | None = None
    disabled:  bool | None = None


class User_in_db(User_data):
    """Internal user model — includes hashed password."""
    hashed_password: str


################################
# Custom exception classes
################################

class ItemNotFoundException(Exception):
    """Raised when an item is not found — handled globally below."""
    def __init__(self, item_id: str):
        self.item_id = item_id


@app.exception_handler(ItemNotFoundException)
async def item_not_found_handler(request: Request, exc: ItemNotFoundException):
    return JSONResponse(
        status_code=status.HTTP_404_NOT_FOUND,
        content={"detail": f"Item {exc.item_id} not found"}
    )


################################
# Dependency functions
################################

# ── Pagination ────────────────────────────────────────────────────────────────

def common_pagination(skip: int = 0, limit: int = 100):
    """Reusable pagination dependency — reads skip/limit from query params."""
    return {"skip": skip, "limit": limit}


# Type alias — avoids repeating Annotated[dict, Depends(common_pagination)] everywhere
CommonPagination = Annotated[dict, Depends(common_pagination)]


class Pagination_Dep:
    """Class-based pagination dependency — FastAPI calls __init__ with query params."""
    def __init__(self, skip: int = 0, limit: int = 100):
        self.skip  = skip
        self.limit = limit


# ── Database ──────────────────────────────────────────────────────────────────

def get_db():
    """
    Fake DB dependency using yield.
    Before yield: open connection (setup).
    After yield:  close connection (cleanup) — runs even if route threw an exception.
    In production: replace with SQLAlchemy SessionLocal().
    """
    db = "db_connected"
    try:
        yield db                     # route gets this value
    except Exception as e:
        print(f"DB error: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Database connection error"
        )
    finally:
        print("Database connection closed")  # always runs — no leaks


def get_user_repo(db=Depends(get_db)):
    """Layer 2 — depends on DB. Returns a fake user repository."""
    return {"user_repo": "user_repo_connected", "db": db}


def get_current_user(token: str, user_repo=Depends(get_user_repo)):
    """
    Layer 3 — depends on user_repo.
    In production: decode JWT token, look up user in DB.
    FastAPI resolves this whole tree automatically per request.
    """
    return {"first_name": "John", "last_name": "Doe", "email": "john.doe@example.com"}



# ── API key guard ─────────────────────────────────────────────────────────────

def verify_api_key(api_key: str = Header(..., description="API key for authentication")):
    """
    Guard dependency — raises 401 if api_key header is wrong.
    Used in dependencies=[Depends(verify_api_key)] on admin routes.
    NestJS equivalent: @UseGuards(ApiKeyGuard)
    """
    if api_key != "secretkey":
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid API key"
        )


################################
# Routes — General
################################

@app.get("/", tags=["general"])
async def root():
    return {"message": "Hello, World!"}


################################
# Routes — Users
################################

@app.get("/users/me", tags=["users"])
async def read_user_me():
    # specific route BEFORE /users/{user_id} — order matters in FastAPI
    return {"user_id": "the current user"}


@app.get("/users/{user_id}", tags=["users"])
async def read_user(user_id: str, q: str | None = None):
    user = None   # replace with real DB lookup
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={"field_error": "User not found"}
        )
    return {"user_id": user_id, "q": q}


@app.get("/users/{user_id}/items/{item_id}", tags=["users"])
async def read_user_item(user_id: str, item_id: str):
    return {"user_id": user_id, "item_id": item_id}


@app.post("/users", tags=["users"])
async def create_user(user: User):
    user_dict = user.model_dump()
    if not user.description:
        user_dict["description"] = "No description provided"
    return user_dict


@app.patch("/users/{user_id}", tags=["users"])
async def update_user(user_id: str, user: User):
    return {"user_id": user_id, "user": user}


# ── UserIn / UserOut / UserInDB pattern ───────────────────────────────────────

@app.post("/userInOut", tags=["users"])
async def create_userInOut(user: UserIn) -> BaseUser:
    # UserIn has password — return type BaseUser strips it out automatically
    # FastAPI filters the response through the return type annotation
    return user


@app.post("/userInOutDatabase", status_code=status.HTTP_201_CREATED, tags=["users"])
async def create_userdb(user_in: UserIn) -> BaseUser:
    # ** unpacks model_dump() dict as keyword args — same as JS spread {...userIn}
    # model_dump() needed because UserIn is a Pydantic object, ** only works on dicts
    # Pydantic object → model_dump() → plain dict → ** → keyword args to UserInDb()
    user_db = UserInDb(**user_in.model_dump(), hash_password="hashed_value_here")
    return user_db


@app.delete("/userInOutDatabase/{id}", status_code=status.HTTP_204_NO_CONTENT, tags=["users"])
async def delete_userdb(id: str):
    # 204 No Content — no body returned
    pass


@app.patch("/userInOutDatabase/{id}", status_code=status.HTTP_200_OK, tags=["users"])
async def patch_userdb(id: str, user: UserIn):
    # exclude_unset=True — only include fields the client actually sent
    # Without this, PATCH would overwrite all fields with defaults (PUT behavior)
    update_data = user.model_dump(exclude_unset=True)
    return {"message": "User updated successfully", "updateData": update_data}


################################
# Routes — Items
################################

# IMPORTANT: specific routes MUST come before generic /items/{item_id}
# FastAPI matches top to bottom — "required" and "boolean" must be above the generic route

@app.get("/items", tags=["items"])
async def read_items(skip: int = 0, limit: int = 10):
    return fake_items_db[skip: skip + limit]


@app.get("/items/required/{item_id}", tags=["items"])
async def read_required_query_parameter(
    item_id: str,
    needy: str,          # required query param — 422 if missing
    skip: int = 0,
    limit: int = 10
):
    return {"item_id": item_id, "needy": needy, "skip": skip, "limit": limit}


@app.get("/items/boolean/{item_id}", tags=["items"])
async def read_boolean_item(item_id: str, short: bool = False):
    # ?short=true / 1 / yes / on  all become Python True
    item = {"item_id": item_id, "short": short}
    if not short:
        item["description"] = "This is a long description of the item"
    return item


@app.get("/items/{item_id}", tags=["items"])  # generic — goes LAST
async def read_item(item_id: int):
    return {"item_id": item_id}


@app.put("/itemlist/{item_id}", tags=["items"])
async def update_item_list(
    *,  # forces all following params to be keyword-only
    item_id:   Annotated[int, Path(title="The ID of the item to get", ge=1, le=1000000)],
    item:      Item | None = None,
    q:         str | None = None,
    user:      User | None = None,
    important: Annotated[int, Body(description="Importance level", gt=0)] = 1
    # Body() tells FastAPI this int comes from JSON body, not query string
):
    results = {"item_id": item_id}
    if q:
        results.update({"q": q})
    if item:
        results.update({"item": item})
    if user:
        results.update({"user": user})
    results.update({"important": important})
    return results


@app.get("/response-model", response_model=List[Item], tags=["items"])
async def read_response_model():
    # response_model filters + validates + serializes the output
    # also documents the response shape in /docs
    return [
        Item(item_id=uuid4(), name="Item 1", description="Desc 1", price=100, tax=10),
        Item(item_id=uuid4(), name="Item 2", description="Desc 2", price=200, tax=20),
        Item(item_id=uuid4(), name="Item 3", description="Desc 3", price=300, tax=30),
    ]


################################
# Routes — Products (validation examples)
################################

@app.get("/products/", tags=["products"])
async def read_product(
    q: Annotated[List[str] | None, Query(max_length=50)] = None
):
    results = {"items": [{"item_id": "Foo"}, {"item_id": "Bar"}]}
    if q:
        results.update({"q": q})
    return results


@app.get("/products/annotated/alias", tags=["products"])
async def read_product_alias(
    q: Annotated[
        List[str] | None,
        Query(
            max_length=50,
            alias="item-query",   # client sends ?item-query=foo, Python sees q
            title="Query string",
            description="Query string for the items to search",
            deprecated=True,      # shows as deprecated in /docs
        )
    ] = None
):
    results = {"items": [{"item_id": "Foo"}, {"item_id": "Bar"}]}
    if q:
        results.update({"q": q})
    return results


# IMPORTANT: /products/filters must come BEFORE /products/{product_id}
@app.get("/products/filters", tags=["products"])
async def read_product_filters(filters: Annotated[FilterParams, Query()]):
    # FilterParams groups all filter query params into one reusable model
    # extra="forbid" means unknown query params return 422 — catches client typos
    return filters


@app.get("/products/{product_id}", tags=["products"])
async def read_product_id(
    product_id: Annotated[int, Path(title="The ID of the product to get", ge=1, le=1000000)]
):
    return {"product_id": product_id}


@app.get("/models/{model_name}", tags=["general"])
async def get_model(model_name: ModelName):
    if model_name is ModelName.alexnet:
        return {"model_name": model_name, "message": "Deep Learning FTW!"}
    elif model_name is ModelName.resnet:
        return {"model_name": model_name, "message": "LeCNN all the images"}
    else:
        return {"model_name": model_name, "message": "Have some residuals"}


################################
# Routes — Cookies & Headers
################################

@app.get("/cookie", tags=["general"])
async def read_cookie(
    cookies:        Annotated[Cookies, Cookie()] = None,
    common_headers: Annotated[CommonHeaders, Header()] = None,
):
    # FastAPI auto-converts underscore ↔ hyphen for headers
    # e.g. if_modified_since in Python ↔ if-modified-since in HTTP
    return {"cookies": cookies, "common_headers": common_headers}


################################
# Routes — Exception handling examples
################################

@app.get("/notifications/{id}", tags=["exceptions"])
async def read_notification(id: str, q: str | None = None):
    notification = None   # replace with real DB lookup
    if not notification:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={"field_error": "Notification not found"}
        )
    return {"notification_id": id, "q": q}


@app.get("/notificationserror/{item_id}", tags=["exceptions"])
async def get_notification(item_id: str):
    # raises ItemNotFoundException — caught globally by item_not_found_handler above
    raise ItemNotFoundException(item_id=item_id)


################################
# Routes — Dependency injection examples
################################

@app.get("/comments", tags=["comments"])
async def get_comments(pagination: CommonPagination):
    # CommonPagination is a type alias for Annotated[dict, Depends(common_pagination)]
    return {"comments": ["Comment 1", "Comment 2", "Comment 3"], "pagination": pagination}


@app.get("/likes", tags=["comments"])
async def get_likes(pagination: Annotated[dict, Depends(common_pagination)]):
    return {"likes": ["Like 1", "Like 2", "Like 3"], "pagination": pagination}


@app.get("/reactions", tags=["comments"])
async def get_reactions(pagination: Annotated[Pagination_Dep, Depends(Pagination_Dep)]):
    # class-based dependency — FastAPI calls Pagination_Dep(skip=..., limit=...)
    return {
        "reactions": ["Reaction 1", "Reaction 2", "Reaction 3"],
        "pagination": {"skip": pagination.skip, "limit": pagination.limit}
    }


@app.get("/profile", tags=["users"])
def get_user_profile(current_user=Depends(get_current_user)):
    # FastAPI resolves the full dependency tree:
    # get_db → get_user_repo → get_current_user → this route
    # get_db is cached within the request — called once even if used by multiple deps
    return current_user


################################
# Admin router
# All routes require api_key header — applied at router level
# NestJS equivalent: @UseGuards(ApiKeyGuard) on the controller
################################
admin_router = APIRouter(
    prefix="/admin",
    tags=["admin"],
    dependencies=[Depends(verify_api_key)]  # applies to all routes in this router
)


@admin_router.get("/users")
async def get_admin_users():
    return {"data": ["user1", "user2", "user3"]}


@admin_router.get("/settings")
async def get_admin_settings():
    return {"data": ["setting1", "setting2", "setting3"]}


# Always include router AFTER defining its routes
app.include_router(admin_router)





################################
# Entry point — allows running with: python main.py
# Also enables VS Code / PyCharm debugger breakpoints
################################
if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)