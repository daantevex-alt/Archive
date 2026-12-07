import uuid

from pydantic import BaseModel, ConfigDict, EmailStr


class Base(BaseModel):
    model_config = ConfigDict(from_attributes=True)


class UserCreate(Base):
    email: EmailStr
    password: str
    age: int
    name: str


class UserResponse(Base):
    email: EmailStr
    age: int
    name: str
    id: uuid.UUID


class UserLogin(Base):
    email: EmailStr
    password: str
