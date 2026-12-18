from datetime import timedelta

import jwt
import pytest

from app.security import (
    create_access_token,
    hash_password,
    read_access_token,
    verify_password,
)

def test_password_is_not_stored_in_cleartext():
    password = "mysecretpassword"
    hashed_password = hash_password(password)
    assert password not in hashed_password

def test_verify_password():
    password = "mysecretpassword"
    hashed_password = hash_password(password)
    assert verify_password(password, hashed_password) is True
    assert verify_password("wrongpassword", hashed_password) is False

def test_expired_token_is_refused():
    token = create_access_token(user_id=42, lifetime=timedelta(seconds=-1))

    with pytest.raises(jwt.ExpiredSignatureError):
        read_access_token(token)




def test_token_contains_the_user_id():
    token = create_access_token(user_id=42)

    assert read_access_token(token) == 42




