from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.api.entries import router as entry_router
from app.api.users import router as user_router
from app.db.session import create_tables
from app.exceptions.exceptions_user import (
    InvalidPassword,
    UserAlreadyExistsException,
    UserDoesNotExistsException,
    invalid_password_handler,
    user_already_exists_handler,
    user_not_found_handler,
)


@asynccontextmanager
async def lifespan(app: FastAPI):
    await create_tables()
    yield


app = FastAPI(
    title="Occult_Archive",
    description="A simple API for Occult Archive",
    version="0.1.0",
    lifespan=lifespan,
)

app.include_router(user_router)
app.include_router(entry_router)


# app.add_...
app.add_exception_handler(UserAlreadyExistsException, user_already_exists_handler)
app.add_exception_handler(InvalidPassword, invalid_password_handler)
app.add_exception_handler(UserDoesNotExistsException, user_not_found_handler)


@app.get("/health", tags=["system"])
async def health():
    return {"status": "ok"}


# POST /entries HTTP/1.1
# Host: example.com
# Content-type: application/json
# Authorization: Bearer greigjore4
#
# {
#     "name": "hello",
#     "category": "hallo's'",
#     "content": "Hallo, World!",
# }


# GET /entries/42 HTTP/1.1
# Host: example.com
# Content-type: application/json
