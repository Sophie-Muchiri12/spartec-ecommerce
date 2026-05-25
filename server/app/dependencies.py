"""
Reusable FastAPI dependencies for authentication.

Any route that needs a logged-in user can declare:
    current_user: User = Depends(get_current_user)
FastAPI will run this file's logic before the route handler runs.
"""

from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import User
from app.security import decode_access_token

# Tells FastAPI how clients send the JWT: Authorization: Bearer <token>
# tokenUrl must match your login endpoint (used in OpenAPI docs, not called here)
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")


def get_current_user(
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(get_db),
) -> User:
    """
    Resolve the JWT from the request into a User row from the database.

    Flow:
    1. oauth2_scheme reads the Bearer token from the Authorization header
    2. decode_access_token validates the JWT and returns the username (sub claim)
    3. We load that user from MySQL; if anything fails, return 401 Unauthorized
    """
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )

    # JWT was invalid, expired, or signed with the wrong secret
    username = decode_access_token(token)
    if username is None:
        raise credentials_exception

    user = db.query(User).filter(User.username == username).first()
    if user is None:
        raise credentials_exception

    return user
