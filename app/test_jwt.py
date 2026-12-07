import time
from datetime import UTC, datetime
from uuid import UUID, uuid4

import jwt

from app.core.security import create_access_token, decode_access_token

user_id = uuid4()

token = create_access_token(user_id)

payload = decode_access_token(token)

assert isinstance(token, str)

assert UUID(payload["sub"]) == user_id

try:
    decode_access_token("invalid_token")
except jwt.InvalidTokenError:
    pass
else:
    raise AssertionError("invalid token")

assert "sub" in payload
assert "exp" in payload
assert isinstance(payload["exp"], int)


now = datetime.now(UTC)

current_time = time.time()

assert payload["exp"] > now

print("JWT:", token)
print("payload:", payload)
print("sub:", payload["sub"])
print("user_id:", user_id)
