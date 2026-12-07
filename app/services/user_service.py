from pydantic import EmailStr

from app.core.security import hash_password, verify_password
from app.db.unit_of_work import UnitOfWork
from app.exceptions.exceptions_user import (
    InvalidPassword,
    UserAlreadyExistsException,
    UserDoesNotExistsException,
)
from app.models.models import User
from app.schemas.schemas_user import UserCreate, UserLogin, UserResponse


class UserService:
    def __init__(self, unit_of_work: UnitOfWork):
        self.unit_of_work = unit_of_work

    async def user_registration(self, user: UserCreate) -> UserResponse:
        async with self.unit_of_work as uow:
            existing_user = await uow.user_repository.get_by_email(user.email)
            if existing_user:
                raise UserAlreadyExistsException(
                    f"User with email {user.email} already exists!"
                )

            hashed_password = hash_password(user.password)

            new_user = User(
                email=user.email,
                password=hashed_password,
                age=user.age,
                name=user.name,
            )
            saved_user = await uow.user_repository.create(new_user)
            return UserResponse.model_validate(saved_user)

    async def user_login(self, user: UserLogin):
        async with self.unit_of_work as uow:
            found_user = await uow.user_repository.get_by_email(user.email)
            if not found_user:
                raise UserDoesNotExistsException(
                    f"User with email {user.email} does not exist!"
                )
            if not verify_password(user.password, found_user.password):
                raise InvalidPassword("Password does not match!")
            return UserResponse.model_validate(found_user)

    async def get_all_users(self) -> list[UserResponse]:
        async with self.unit_of_work as uow:
            users = await uow.user_repository.get_all_users()
        if not users:
            return []
        return [UserResponse.model_validate(user) for user in users]

    async def get_user_by_email(self, email: EmailStr) -> UserResponse | None:
        async with self.unit_of_work as uow:
            user = await uow.user_repository.get_by_email(email)
            if not user:
                return None
        return UserResponse.model_validate(user)