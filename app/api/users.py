from fastapi import APIRouter, Depends

from app.dependecies import get_user_service
from app.schemas.schemas_user import UserCreate, UserLogin, UserResponse
from app.services.user_service import UserService

router = APIRouter()


@router.post("/create_user", response_model=UserResponse, status_code=201)
async def register(
    user_create: UserCreate, user_service: UserService = Depends(get_user_service)
):
    return await user_service.user_registration(user=user_create)


@router.post("/login", response_model=UserResponse)
async def login(
    user_login: UserLogin, user_service: UserService = Depends(get_user_service)
):
    return await user_service.user_login(user=user_login)


@router.get("/get_users", response_model=list[UserResponse])
async def get_users(
    user_service: UserService = Depends(get_user_service),
) -> list[UserResponse]:
    return await user_service.get_all_users()


@router.get("/get_user_by_email", response_model=UserResponse)
async def get_user_by_email(
    email: str, user_service: UserService = Depends(get_user_service)
):
    return await user_service.get_user_by_email(email=email)
