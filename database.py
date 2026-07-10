"""
Database configuration and session management.
Uses SQLite with SQLAlchemy ORM.
"""

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# SQLite database file path (created automatically on first run)
DATABASE_URL = "sqlite:///./gym.db"

# connect_args needed for SQLite with FastAPI (allows multi-thread access)
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})

# Session factory — each request gets its own database session
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base class for all database models
Base = declarative_base()


def get_db():
    """
    Dependency that provides a database session per request.
    Closes the session when the request is finished.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
