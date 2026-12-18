from typing import Annotated

import jwt
from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from app import services
from app.database import get_session
from app.models import Role, User
from app.schemas import Token
from app.security import create_access_token, read_access_token
router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/login", response_model=Token)
def login(
    form: Annotated[OAuth2PasswordRequestForm, Depends()],
    session: Annotated[Session, Depends(get_session)],
) -> Token:
    try:
        user = services.authenticate(session, form.username, form.password)
    except services.InvalidCredentials:
        raise HTTPException(status_code=401, detail="E-mail ou mot de passe incorrect")
    return Token(access_token=create_access_token(user.id))

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/login")


def get_current_user(
    token: Annotated[str, Depends(oauth2_scheme)],
    session: Annotated[Session, Depends(get_session)],
) -> User:
    error = HTTPException(
        status_code=401,
        detail="Connexion requise",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        user_id = read_access_token(token)
    except jwt.InvalidTokenError:
        raise error

    user = session.get(User, user_id)
    if user is None or user.employee.archived_at is not None:
        raise error
    return user


def require_hr(user: Annotated[User, Depends(get_current_user)]) -> User:
    if user.role != Role.HR:
        raise HTTPException(status_code=403, detail="Action réservée à la RH")
    return user
