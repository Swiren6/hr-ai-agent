from datetime import UTC, datetime, timedelta

import jwt
from pwdlib import PasswordHash

from app.config import settings

ALGORITHM = "HS256"
TOKEN_LIFETIME = timedelta(minutes=30)
password_hash = PasswordHash.recommended()


def hash_password(password: str) -> str:
    return password_hash.hash(password)


def verify_password(password: str, hashed_password: str) -> bool:
    return password_hash.verify(password, hashed_password)



def create_access_token(user_id: int, lifetime: timedelta = TOKEN_LIFETIME) -> str:
    payload = {"sub": str(user_id), "exp": datetime.now(UTC) + lifetime}
    return jwt.encode(payload, settings.jwt_secret, algorithm=ALGORITHM)


def read_access_token(token: str) -> int:
    payload = jwt.decode(token, settings.jwt_secret, algorithms=[ALGORITHM])
    return int(payload["sub"])

def test_token_contains_the_user_id():
    token = create_access_token(user_id=42)

    assert read_access_token(token) == 42