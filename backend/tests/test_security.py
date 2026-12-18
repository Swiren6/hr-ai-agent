from app.security import hash_password, verify_password

def test_password_is_not_stored_in_cleartext():
    password = "mysecretpassword"
    hashed_password = hash_password(password)
    assert password not in hashed_password

def test_verify_password():
    password = "mysecretpassword"
    hashed_password = hash_password(password)
    assert verify_password(password, hashed_password) is True
    assert verify_password("wrongpassword", hashed_password) is False