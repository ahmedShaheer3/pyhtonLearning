from fastapi import FastAPI, HTTPException, Query, Body, Cookie, Header, Path, status, Request
from fastapi.responses import JSONResponse
from enum import Enum
from typing import Annotated, List, Literal
from pydantic import BaseModel, field_validator, Field,  HttpUrl
from uuid import UUID, uuid4
from fastapi.exceptions import RequestValidationError

app = FastAPI()

fake_items_db = [{"item_name": "Foo"}, {"item_name": "Bar"}, {"item_name": "Baz"}]


class ModelName(str, Enum):
    alexnet = "alexnet"
    resnet = "resnet"
    lenet = "lenet"


################################
# Path parameters
################################

@app.get("/")
async def root():
    return {"message": "Hello, World!"}


@app.get('/users/me')
async def read_user_me():
    return {"user_id": "the current user"}


@app.get('/users/{user_id}')
async def read_user(user_id: str, q: str | None = None):
    user = False
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail={"field_error": "User not found"})
    return {"user_id": user_id, "q": q}


@app.get('/users/{user_id}/items/{item_id}')
async def read_user_item(user_id: str, item_id: str):
    return {"user_id": user_id, "item_id": item_id}


@app.get('/models/{model_name}')
async def get_model(model_name: ModelName):
    if model_name is ModelName.alexnet:
        return {"model_name": model_name, "message": "Deep Learning FTW!"}
    elif model_name is ModelName.resnet:
        return {"model_name": model_name, "message": "LeCNN all the images"}
    else:
        return {"model_name": model_name, "message": "Have some residuals"}


################################
# Query parameters
################################

@app.get("/items")
async def read_items(skip: int = 0, limit: int = 10):
    return fake_items_db[skip: skip + limit]


# Specific routes BEFORE generic /items/{item_id}
@app.get("/items/required/{item_id}")
async def read_required_query_parameter(item_id: str, needy: str, skip: int = 0, limit: int = 10):
    return {"item_id": item_id, "needy": needy, "skip": skip, "limit": limit}


# Boolean query param: ?short=true / 1 / yes / on all become Python True
@app.get('/items/boolean/{item_id}')
async def read_boolean_item(item_id: str, short: bool = False):
    item = {"item_id": item_id, "short": short}
    if not short:
        item['description'] = "This is a long description of the item"
    return item


# Generic route — AFTER all specific /items/... routes
@app.get("/items/{item_id}")
async def read_item(item_id: int):
    return {"item_id": item_id}


################################
# Request body
################################

class User(BaseModel):
    first_name: str = Field(default="John", title="The first name of the user")
    last_name: str | None = Field(default=None, title="The last name of the user")
    email: str
    phone_number: str | None = None
    description: str | None = None
    user_balance: float

    @field_validator('user_balance')
    @classmethod
    def validate_user_balance(cls, v):
        if v < 0:
            raise ValueError("User balance cannot be negative")
        return v


@app.post('/users')
async def create_user(user: User):
    user_dict = user.model_dump()
    if not user.description:
        user_dict['description'] = "No description provided"
    return user_dict


@app.patch('/users/{user_id}')
async def update_user(user_id: str, user: User):
    return {"user_id": user_id, "user": user}


################################
# Query and path parameter validation
################################

@app.get("/products/")
async def read_product(q: Annotated[List[str] | None, Query(max_length=50)] = None):
    results = {"items": [{"item_id": "Foo"}, {"item_id": "Bar"}]}
    if q:
        results.update({"q": q})
    return results


@app.get("/products/annotated/alias")
async def read_product_alias(
    q: Annotated[
        List[str] | None,
        Query(
            max_length=50,
            alias="item-query",
            title="Query string",
            description="Query string for the items to search",
            deprecated=True,
        )
    ] = None
):
    results = {"items": [{"item_id": "Foo"}, {"item_id": "Bar"}]}
    if q:
        results.update({"q": q})
    return results


################################
# Query parameter model
################################

class FilterParams(BaseModel):
    model_config = {"extra": "forbid"}  # reject unknown query params

    limit: int = Field(default=10, ge=1, le=100)
    order_by: Literal["created_at", "updated_at"] = Field(default="created_at")
    skip: int = Field(default=0, ge=0)
    tags: List[str] = Field(default_factory=list)
    # set[str] — no duplicates, Pydantic deduplicates incoming array automatically
    tags_set: set[str] = Field(default_factory=set)


# Specific route BEFORE generic /products/{product_id}
@app.get("/products/filters")
async def read_product_filters(filters: Annotated[FilterParams, Query()]):
    return filters


@app.get("/products/{product_id}")
async def read_product_id(
    product_id: Annotated[int, Path(title="The ID of the product to get", ge=1, le=1000000)]
):
    return {"product_id": product_id}


################################
# Request body — multiple parameters + nested models
################################

class Image(BaseModel):
    url: HttpUrl                   # validates http/https URL automatically
    name: str
    # default_factory=dict — fresh dict per instance (never share mutable defaults)
    meta_data: dict[str, str] = Field(
        default_factory=dict,
        description="The metadata of the image",
        json_schema_extra={"example": {"width": "800", "height": "600"}}
    )

# we use the default_factory for mutable object like list, set, dict because it will create a new instance for each item
class Item(BaseModel):
    # default_factory=uuid4 — generates a NEW uuid for every Item instance
    # default=uuid4() would give every item the SAME uuid (generated once at class load)
    item_id: UUID = Field(default_factory=uuid4, title="The ID of the item")
    name: str
    description: str | None = None
    price: float
    tax: float | None = None
    tags: List[str] = Field(default_factory=list)
    tags_set: set[str] = Field(default_factory=set)
    image: Image | None = None    # nested model — Pydantic validates recursively


# * forces keyword-only args — needed when mixing path, multiple body models, Body()
@app.put("/itemlist/{item_id}")
async def update_item_list(
    *,
    item_id: Annotated[int, Path(title="The ID of the item to get", ge=1, le=1000000)],
    item: Item | None = None,
    q: str | None = None,
    user: User | None = None,
    # Body() tells FastAPI this comes from JSON body, not query string
    important: Annotated[int, Body(description="The importance level of the item", gt=0)] = 1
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

################################
##### Cookie parameters ########
################################

class Cookies(BaseModel):
    model_config = {"extra": "forbid"}
    session_id: str                         # also: typo "sesson_id" → "session_id"
    facebook_tracker: str | None = None
    google_tracker: str | None = None


class CommonHeaders(BaseModel):
    host: str
    save_data: bool
    if_modified_since: str | None = None
    traceparent: str | None = None
    x_tag: list[str] = Field(default_factory=list)
    authorization: str | None = None


@app.get("/cookie")
async def read_cookie(
    cookies: Annotated[Cookies, Cookie()] = None,
    common_headers: Annotated[CommonHeaders, Header()] = None,
):
    return {"cookies": cookies, "common_headers": common_headers}


################################
# Response and request  model types
################################

# this will return a list of items and also validate the result  alsp serialize the data into json 
# this will also limitm and flter the output data for security and performance reasons
@app.get("/response-model", response_model=List[Item])
async def read_response_model():
    return [
        Item(item_id=uuid4(), name="Item 1", description="Item 1 description", price=100, tax=10),
        Item(item_id=uuid4(), name="Item 2", description="Item 2 description", price=200, tax=20),
        Item(item_id=uuid4(), name="Item 3", description="Item 3 description", price=300, tax=30),
    ]

# Don't do this in production!
# @app.post("/user/")
# async def create_user(user: UserIn) -> UserIn:
#     return user
# Instead of duplicating fields across UserIn and UserOut...
class BaseUser(BaseModel):
    username: str
    email: str
    full_name: str | None = None

class UserIn(BaseUser):
    password: str

class UserOut(BaseUser):
    pass

class UserInDb(BaseUser):
    hash_password: str

# declare in and out of the model to validate the data and serialize the data into json
# this will pass only the base user
@app.post("/userInOut")
async def create_userInOut(user: UserIn) -> BaseUser:  # return type filters it
    return user

# * is for getting all the argument imn tuple form and ** means get all the argument in dictionary form
# *args and **kwargs are used to get all the argument in tuple and dictionary form respectively
# def my_func(*args, **kwargs):
#     print(args)    # tuple — positional values only: (1, 2, 3)
#     print(kwargs)  # dict  — key + value pairs: {"name": "John", "age": 25}

# my_func(1, 2, 3, name="John", age=25)
# ** is queal to the ... operator in javascript
# in js we used apread operatior like this user_db = UserInDB(...user_in, hashed_password=hashed)
# in pyhton we do this like this user_db = UserInDB(**user_in, hashed_password=hashed)
# we use the model dump because  the UserIn return into pudantic model that why we need to make it into dict thas why we are using model.dump
# Pydantic object   →  model_dump()  →   plain dict   →   **   →   keyword args
# UserIn instance        converts         { k: v }        unpacks     k=v, k=v
@app.post("/userInOutDatabase",status_code=status.HTTP_201_CREATED)
async def create_userdb(user_in: UserIn) -> BaseUser:  # return type filters it
    #hashed = hash_password(user_in.password)
    # ** unpacks the dict — like JS spread operator {...userIn, hashedPassword}
    user_db = UserInDb(**user_in.model_dump(), hash_password="12345")
    #return user_db
    return user_db
# we can also use the status_code to return the status code of the response
@app.delete("/userInOutDatabase/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_userdb(id: str):
    return {"message": "User deleted successfully"}

@app.patch("/userInOutDatabase/{id}", status_code=status.HTTP_200_OK)
async def update_userdb(id: str, user: UserIn):
    # this is wor patch pattern always use the exclude_unset=True to update the data only whihc is sent by the clent only
    # not the whole data
    updateData = user.model_dump(exclude_unset=True)
    return {"message": "User deleted successfully","updateData": updateData}


################################
# Exception handling
################################
@app.get('/notifications/{id}')
async def read_notification(id: str, q: str | None = None):
    notification = False
    if not notification:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail={"field_error": "Notification not found"})
    return {"notification_id": id, "q": q}

# custom exception handler
class ItemNotFoundException(Exception):
    def __init__(self, item_id:str):
        self.item_id = item_id

@app.exception_handler(ItemNotFoundException)
async def item_not_found_handler(request: Request, exc: ItemNotFoundException):
    return JSONResponse(status_code=status.HTTP_404_NOT_FOUND, content={"detail": f"Item {exc.item_id} not found"})

# global exception
@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    return JSONResponse(
        status_code=422,
        content={
            "error": "Validation failed",
            "details": exc.errors(),   # list of field errors
            "body": exc.body           # what was actually sent
        }
    )

@app.get("/notificationserror/{item_id}")
async def get_notification(item_id: str):
    raise ItemNotFoundException(item_id=item_id)