"""
SQLAlchemy database models.
Each class maps to a table in the SQLite database.
"""

from datetime import datetime, date

from sqlalchemy import Column, Integer, String, Float, Date, DateTime, ForeignKey
from sqlalchemy.orm import relationship

from database import Base


class User(Base):
    """Stores user account and profile information."""

    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    email = Column(String(150), unique=True, nullable=False, index=True)
    password = Column(String(255), nullable=False)  # hashed password
    age = Column(Integer, nullable=False)
    gender = Column(String(20), nullable=False)
    height = Column(Float, nullable=False)  # in cm
    weight = Column(Float, nullable=False)  # in kg
    created_at = Column(DateTime, default=datetime.utcnow)

    # Relationships to workout and meal logs
    workout_logs = relationship("WorkoutLog", back_populates="user")
    meal_logs = relationship("MealLog", back_populates="user")


class Exercise(Base):
    """Default exercise database with calories burned per minute."""

    __tablename__ = "exercises"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), unique=True, nullable=False)
    category = Column(String(50), nullable=False)
    calories_per_minute = Column(Float, nullable=False)

    workout_logs = relationship("WorkoutLog", back_populates="exercise")


class Meal(Base):
    """Default meal database with calories per serving."""

    __tablename__ = "meals"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), unique=True, nullable=False)
    calories_per_serving = Column(Float, nullable=False)

    meal_logs = relationship("MealLog", back_populates="meal")


class WorkoutLog(Base):
    """Records a user's workout session."""

    __tablename__ = "workout_logs"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    exercise_id = Column(Integer, ForeignKey("exercises.id"), nullable=False)
    duration = Column(Integer, nullable=False)  # in minutes
    calories_burned = Column(Float, nullable=False)
    workout_date = Column(Date, default=date.today)

    user = relationship("User", back_populates="workout_logs")
    exercise = relationship("Exercise", back_populates="workout_logs")


class MealLog(Base):
    """Records a user's meal entry."""

    __tablename__ = "meal_logs"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    meal_id = Column(Integer, ForeignKey("meals.id"), nullable=False)
    servings = Column(Float, nullable=False)
    calories_consumed = Column(Float, nullable=False)
    meal_date = Column(Date, default=date.today)

    user = relationship("User", back_populates="meal_logs")
    meal = relationship("Meal", back_populates="meal_logs")
