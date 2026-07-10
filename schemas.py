"""
Pydantic schemas for form validation and data transfer.
These are separate from database models to keep validation logic clean.
"""

from pydantic import BaseModel, EmailStr, Field


class UserRegister(BaseModel):
    """Data required to create a new account."""

    name: str = Field(min_length=2, max_length=100)
    email: EmailStr
    password: str = Field(min_length=6, max_length=100)
    age: int = Field(ge=10, le=120)
    gender: str = Field(min_length=1, max_length=20)
    height: float = Field(gt=0, le=300)  # cm
    weight: float = Field(gt=0, le=500)  # kg


class UserLogin(BaseModel):
    """Data required to log in."""

    email: EmailStr
    password: str


class ProfileUpdate(BaseModel):
    """Fields a user can update on their profile."""

    age: int = Field(ge=10, le=120)
    height: float = Field(gt=0, le=300)
    weight: float = Field(gt=0, le=500)


class WorkoutCreate(BaseModel):
    """Data for logging a new workout."""

    exercise_id: int
    duration: int = Field(gt=0, le=600)  # max 10 hours


class WorkoutUpdate(BaseModel):
    """Data for editing an existing workout."""

    exercise_id: int
    duration: int = Field(gt=0, le=600)


class MealCreate(BaseModel):
    """Data for logging a new meal."""

    meal_id: int
    servings: float = Field(gt=0, le=50)


class MealUpdate(BaseModel):
    """Data for editing an existing meal log."""

    meal_id: int
    servings: float = Field(gt=0, le=50)
