"""
Database operations (Create, Read, Update, Delete).
All SQL queries are kept here for easy reading.
"""

from datetime import date

from sqlalchemy.orm import Session
from sqlalchemy import func

from models import User, Exercise, Meal, WorkoutLog, MealLog
from schemas import UserRegister, ProfileUpdate, WorkoutCreate, WorkoutUpdate, MealCreate, MealUpdate
from auth import hash_password


# ── Default data inserted on first run ──────────────────────────────────────

DEFAULT_EXERCISES = [
    ("Running", "Cardio", 11.0),
    ("Walking", "Cardio", 4.0),
    ("Cycling", "Cardio", 8.0),
    ("Push-ups", "Strength", 7.0),
    ("Squats", "Strength", 6.0),
    ("Pull-ups", "Strength", 8.0),
    ("Swimming", "Cardio", 10.0),
    ("Jump Rope", "Cardio", 12.0),
    ("Bench Press", "Strength", 5.0),
    ("Deadlift", "Strength", 6.0),
]

DEFAULT_MEALS = [
    ("Rice", 200),
    ("Chicken Breast", 165),
    ("Egg", 78),
    ("Milk", 150),
    ("Banana", 105),
    ("Apple", 95),
    ("Oats", 150),
    ("Bread", 80),
    ("Paneer", 265),
]


def seed_database(db: Session) -> None:
    """Insert default exercises and meals if the tables are empty."""
    if db.query(Exercise).count() == 0:
        for name, category, cal in DEFAULT_EXERCISES:
            db.add(Exercise(name=name, category=category, calories_per_minute=cal))

    if db.query(Meal).count() == 0:
        for name, cal in DEFAULT_MEALS:
            db.add(Meal(name=name, calories_per_serving=cal))

    db.commit()


# ── User operations ─────────────────────────────────────────────────────────

def get_user_by_email(db: Session, email: str) -> User | None:
    """Find a user by email address."""
    return db.query(User).filter(User.email == email).first()


def create_user(db: Session, data: UserRegister) -> User:
    """Register a new user with a hashed password."""
    user = User(
        name=data.name,
        email=data.email,
        password=hash_password(data.password),
        age=data.age,
        gender=data.gender,
        height=data.height,
        weight=data.weight,
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


def update_profile(db: Session, user: User, data: ProfileUpdate) -> User:
    """Update the user's age, height, and weight."""
    user.age = data.age
    user.height = data.height
    user.weight = data.weight
    db.commit()
    db.refresh(user)
    return user


# ── Exercise & Meal lookups ─────────────────────────────────────────────────

def get_all_exercises(db: Session) -> list[Exercise]:
    """Return all exercises ordered by name."""
    return db.query(Exercise).order_by(Exercise.name).all()


def get_exercise_by_id(db: Session, exercise_id: int) -> Exercise | None:
    """Find a single exercise by id."""
    return db.query(Exercise).filter(Exercise.id == exercise_id).first()


def get_all_meals(db: Session) -> list[Meal]:
    """Return all meals ordered by name."""
    return db.query(Meal).order_by(Meal.name).all()


def get_meal_by_id(db: Session, meal_id: int) -> Meal | None:
    """Find a single meal by id."""
    return db.query(Meal).filter(Meal.id == meal_id).first()


# ── Workout log operations ──────────────────────────────────────────────────

def create_workout_log(db: Session, user_id: int, data: WorkoutCreate) -> WorkoutLog | None:
    """Log a workout and auto-calculate calories burned."""
    exercise = get_exercise_by_id(db, data.exercise_id)
    if exercise is None:
        return None

    calories_burned = data.duration * exercise.calories_per_minute

    log = WorkoutLog(
        user_id=user_id,
        exercise_id=data.exercise_id,
        duration=data.duration,
        calories_burned=calories_burned,
        workout_date=date.today(),
    )
    db.add(log)
    db.commit()
    db.refresh(log)
    return log


def get_user_workouts(db: Session, user_id: int) -> list[WorkoutLog]:
    """Return all workout logs for a user, newest first."""
    return (
        db.query(WorkoutLog)
        .filter(WorkoutLog.user_id == user_id)
        .order_by(WorkoutLog.workout_date.desc(), WorkoutLog.id.desc())
        .all()
    )


def get_workout_log(db: Session, log_id: int, user_id: int) -> WorkoutLog | None:
    """Find a workout log that belongs to the given user."""
    return (
        db.query(WorkoutLog)
        .filter(WorkoutLog.id == log_id, WorkoutLog.user_id == user_id)
        .first()
    )


def update_workout_log(db: Session, log: WorkoutLog, data: WorkoutUpdate) -> WorkoutLog | None:
    """Update a workout log and recalculate calories."""
    exercise = get_exercise_by_id(db, data.exercise_id)
    if exercise is None:
        return None

    log.exercise_id = data.exercise_id
    log.duration = data.duration
    log.calories_burned = data.duration * exercise.calories_per_minute
    db.commit()
    db.refresh(log)
    return log


def delete_workout_log(db: Session, log: WorkoutLog) -> None:
    """Delete a workout log entry."""
    db.delete(log)
    db.commit()


# ── Meal log operations ─────────────────────────────────────────────────────

def create_meal_log(db: Session, user_id: int, data: MealCreate) -> MealLog | None:
    """Log a meal and auto-calculate calories consumed."""
    meal = get_meal_by_id(db, data.meal_id)
    if meal is None:
        return None

    calories_consumed = data.servings * meal.calories_per_serving

    log = MealLog(
        user_id=user_id,
        meal_id=data.meal_id,
        servings=data.servings,
        calories_consumed=calories_consumed,
        meal_date=date.today(),
    )
    db.add(log)
    db.commit()
    db.refresh(log)
    return log


def get_user_meals(db: Session, user_id: int) -> list[MealLog]:
    """Return all meal logs for a user, newest first."""
    return (
        db.query(MealLog)
        .filter(MealLog.user_id == user_id)
        .order_by(MealLog.meal_date.desc(), MealLog.id.desc())
        .all()
    )


def get_meal_log(db: Session, log_id: int, user_id: int) -> MealLog | None:
    """Find a meal log that belongs to the given user."""
    return (
        db.query(MealLog)
        .filter(MealLog.id == log_id, MealLog.user_id == user_id)
        .first()
    )


def update_meal_log(db: Session, log: MealLog, data: MealUpdate) -> MealLog | None:
    """Update a meal log and recalculate calories."""
    meal = get_meal_by_id(db, data.meal_id)
    if meal is None:
        return None

    log.meal_id = data.meal_id
    log.servings = data.servings
    log.calories_consumed = data.servings * meal.calories_per_serving
    db.commit()
    db.refresh(log)
    return log


def delete_meal_log(db: Session, log: MealLog) -> None:
    """Delete a meal log entry."""
    db.delete(log)
    db.commit()


# ── Dashboard statistics ────────────────────────────────────────────────────

def get_dashboard_stats(db: Session, user_id: int) -> dict:
    """
    Calculate today's calorie stats and total log counts.
    Net Calories = Consumed - Burned
    """
    today = date.today()

    calories_burned = (
        db.query(func.coalesce(func.sum(WorkoutLog.calories_burned), 0))
        .filter(WorkoutLog.user_id == user_id, WorkoutLog.workout_date == today)
        .scalar()
    )

    calories_consumed = (
        db.query(func.coalesce(func.sum(MealLog.calories_consumed), 0))
        .filter(MealLog.user_id == user_id, MealLog.meal_date == today)
        .scalar()
    )

    total_workouts = db.query(WorkoutLog).filter(WorkoutLog.user_id == user_id).count()
    total_meals = db.query(MealLog).filter(MealLog.user_id == user_id).count()

    return {
        "calories_burned": round(float(calories_burned), 1),
        "calories_consumed": round(float(calories_consumed), 1),
        "net_calories": round(float(calories_consumed) - float(calories_burned), 1),
        "total_workouts": total_workouts,
        "total_meals": total_meals,
    }
