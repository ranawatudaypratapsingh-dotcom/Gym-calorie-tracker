"""
Authentication helpers.
Uses bcrypt for password hashing and server-side sessions (no JWT).
"""

from passlib.context import CryptContext
from fastapi import Request, HTTPException
from sqlalchemy.orm import Session

from models import User

# Password hashing configuration
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# Session key used to store logged-in user id
SESSION_USER_KEY = "user_id"


def hash_password(password: str) -> str:
    """Convert a plain-text password into a secure hash."""
    return pwd_context.hash(password)


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Check if a plain-text password matches the stored hash."""
    return pwd_context.verify(plain_password, hashed_password)


def login_user(request: Request, user_id: int) -> None:
    """Store the user id in the session after successful login."""
    request.session[SESSION_USER_KEY] = user_id


def logout_user(request: Request) -> None:
    """Remove the user from the session on logout."""
    request.session.pop(SESSION_USER_KEY, None)


def get_current_user_id(request: Request) -> int | None:
    """Return the logged-in user's id, or None if not logged in."""
    return request.session.get(SESSION_USER_KEY)


def get_current_user(request: Request, db: Session) -> User | None:
    """Return the full User object for the logged-in user."""
    user_id = get_current_user_id(request)
    if user_id is None:
        return None
    return db.query(User).filter(User.id == user_id).first()


def require_login(request: Request, db: Session) -> User:
    """
    Return the logged-in user or raise an error.
    Used to protect pages that need authentication.
    """
    user = get_current_user(request, db)
    if user is None:
        raise HTTPException(status_code=303, headers={"Location": "/login"})
    return user
