from fastapi import Request
from fastapi.responses import JSONResponse


class UserAlreadyExistsException(Exception):
    pass


class UserDoesNotExistsException(Exception):
    pass


class InvalidPassword(Exception):
    pass


async def user_already_exists_handler(
    request: Request, exc: UserAlreadyExistsException
):
    return JSONResponse(status_code=409, content={"detail": str(exc)})


async def user_not_found_handler(request: Request, exc: UserDoesNotExistsException):
    return JSONResponse(status_code=404, content={"detail": str(exc)})


async def invalid_password_handler(request: Request, exc: InvalidPassword):
    return JSONResponse(status_code=401, content={"detail": str(exc)})
