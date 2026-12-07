from datetime import UTC, datetime, timedelta
from uuid import UUID

import bcrypt
import jwt

from app.core.config import settings


def hash_password(password: str) -> str:
    password_code = password.encode("utf-8")
    password_salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(password_code, password_salt)
    return hashed.decode("utf-8")


def verify_password(password: str, hash_password: str) -> bool:
    return bcrypt.checkpw(password.encode("utf-8"), hash_password.encode("utf-8"))


def create_access_token(user_id: UUID) -> str:
    now = datetime.now(UTC)
    expires = now + timedelta(minutes=settings.access_token_expire_minutes)
    payload = {"exp": expires, "sub": str(user_id)}

    jwt_token = jwt.encode(
        algorithm=settings.algorithm, payload=payload, key=settings.secret_key
    )
    return jwt_token


def decode_access_token(token: str) -> dict:
    return jwt.decode(token, key=settings.secret_key, algorithms=[settings.algorithm])
