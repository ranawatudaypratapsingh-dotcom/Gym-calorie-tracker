"""
Gym Calorie Tracker — Main Application Entry Point

Starts the FastAPI server, configures middleware,
creates database tables, and registers all routes.
"""

from fastapi import FastAPI, Request, Depends
from fastapi.responses import RedirectResponse, HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from starlette.middleware.sessions import SessionMiddleware
from sqlalchemy.orm import Session

from database import engine, Base, get_db, SessionLocal
from auth import get_current_user
import crud
from routers import users, workouts, meals

# Create the FastAPI application
app = FastAPI(title="Gym Calorie Tracker", version="1.0.0")

# Session middleware for login/logout (uses signed cookies, not JWT)
app.add_middleware(SessionMiddleware, secret_key="gym-calorie-tracker-secret-key-change-in-production")

# Serve CSS and JavaScript files from /static
app.mount("/static", StaticFiles(directory="static"), name="static")

# Jinja2 template engine for HTML pages
templates = Jinja2Templates(directory="templates")

# Register route modules
app.include_router(users.router)
app.include_router(workouts.router)
app.include_router(meals.router)


@app.on_event("startup")
def startup():
    """
    Run once when the server starts.
    Creates all database tables and inserts default exercises/meals.
    """
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        crud.seed_database(db)
    finally:
        db.close()


@app.get("/")
def home(request: Request, db: Session = Depends(get_db)):
    """Redirect to dashboard if logged in, otherwise to login."""
    if get_current_user(request, db):
        return RedirectResponse("/dashboard", status_code=303)
    return RedirectResponse("/login", status_code=303)


@app.get("/dashboard", response_class=HTMLResponse)
def dashboard(request: Request, db: Session = Depends(get_db)):
    """Show today's calorie statistics and summary cards."""
    user = get_current_user(request, db)
    if not user:
        return RedirectResponse("/login", status_code=303)

    stats = crud.get_dashboard_stats(db, user.id)

    return templates.TemplateResponse(
        "dashboard.html",
        {"request": request, "user": user, "stats": stats},
    )


@app.get("/history", response_class=HTMLResponse)
def history_page(request: Request, db: Session = Depends(get_db)):
    """Show combined workout and meal history."""
    user = get_current_user(request, db)
    if not user:
        return RedirectResponse("/login", status_code=303)

    workouts = crud.get_user_workouts(db, user.id)
    meal_logs = crud.get_user_meals(db, user.id)

    return templates.TemplateResponse(
        "history.html",
        {
            "request": request,
            "user": user,
            "workouts": workouts,
            "meal_logs": meal_logs,
        },
    )


# ── REST API Endpoints (for demonstration / testing) ────────────────────────

@app.get("/api/exercises")
def api_exercises(db: Session = Depends(get_db)):
    """Return all exercises as JSON."""
    exercises = crud.get_all_exercises(db)
    return [
        {
            "id": e.id,
            "name": e.name,
            "category": e.category,
            "calories_per_minute": e.calories_per_minute,
        }
        for e in exercises
    ]


@app.get("/api/meals")
def api_meals(db: Session = Depends(get_db)):
    """Return all meals as JSON."""
    meals = crud.get_all_meals(db)
    return [
        {"id": m.id, "name": m.name, "calories_per_serving": m.calories_per_serving}
        for m in meals
    ]


@app.get("/api/dashboard")
def api_dashboard(request: Request, db: Session = Depends(get_db)):
    """Return dashboard stats as JSON for the logged-in user."""
    user = get_current_user(request, db)
    if not user:
        return {"error": "Not authenticated"}
    return crud.get_dashboard_stats(db, user.id)
