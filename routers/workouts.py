"""
Workout logging and history routes.
Handles creating, viewing, editing, and deleting workout logs.
"""

from fastapi import APIRouter, Request, Form, Depends
from fastapi.responses import RedirectResponse, HTMLResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session

from database import get_db
from auth import get_current_user
import crud

router = APIRouter()
templates = Jinja2Templates(directory="templates")


@router.get("/workouts", response_class=HTMLResponse)
def workouts_page(request: Request, db: Session = Depends(get_db)):
    """Show workout logging form and workout history."""
    user = get_current_user(request, db)
    if not user:
        return RedirectResponse("/login", status_code=303)

    exercises = crud.get_all_exercises(db)
    workouts = crud.get_user_workouts(db, user.id)

    return templates.TemplateResponse(
        "workouts.html",
        {
            "request": request,
            "user": user,
            "exercises": exercises,
            "workouts": workouts,
            "error": None,
            "success": None,
            "editing": None,
        },
    )


@router.post("/workouts")
def log_workout(
    request: Request,
    exercise_id: int = Form(...),
    duration: int = Form(...),
    db: Session = Depends(get_db),
):
    """Log a new workout entry."""
    user = get_current_user(request, db)
    if not user:
        return RedirectResponse("/login", status_code=303)

    exercises = crud.get_all_exercises(db)
    workouts = crud.get_user_workouts(db, user.id)

    if duration <= 0 or duration > 600:
        return templates.TemplateResponse(
            "workouts.html",
            {
                "request": request,
                "user": user,
                "exercises": exercises,
                "workouts": workouts,
                "error": "Duration must be between 1 and 600 minutes.",
                "success": None,
                "editing": None,
            },
        )

    from schemas import WorkoutCreate

    log = crud.create_workout_log(db, user.id, WorkoutCreate(exercise_id=exercise_id, duration=duration))

    if log is None:
        return templates.TemplateResponse(
            "workouts.html",
            {
                "request": request,
                "user": user,
                "exercises": exercises,
                "workouts": workouts,
                "error": "Invalid exercise selected.",
                "success": None,
                "editing": None,
            },
        )

    return RedirectResponse("/workouts", status_code=303)


@router.get("/workouts/{log_id}/edit", response_class=HTMLResponse)
def edit_workout_page(log_id: int, request: Request, db: Session = Depends(get_db)):
    """Show the edit form for a specific workout."""
    user = get_current_user(request, db)
    if not user:
        return RedirectResponse("/login", status_code=303)

    log = crud.get_workout_log(db, log_id, user.id)
    if not log:
        return RedirectResponse("/workouts", status_code=303)

    exercises = crud.get_all_exercises(db)
    workouts = crud.get_user_workouts(db, user.id)

    return templates.TemplateResponse(
        "workouts.html",
        {
            "request": request,
            "user": user,
            "exercises": exercises,
            "workouts": workouts,
            "error": None,
            "success": None,
            "editing": log,
        },
    )


@router.post("/workouts/{log_id}/edit")
def update_workout(
    log_id: int,
    request: Request,
    exercise_id: int = Form(...),
    duration: int = Form(...),
    db: Session = Depends(get_db),
):
    """Update an existing workout log."""
    user = get_current_user(request, db)
    if not user:
        return RedirectResponse("/login", status_code=303)

    log = crud.get_workout_log(db, log_id, user.id)
    exercises = crud.get_all_exercises(db)
    workouts = crud.get_user_workouts(db, user.id)

    if not log:
        return RedirectResponse("/workouts", status_code=303)

    if duration <= 0 or duration > 600:
        return templates.TemplateResponse(
            "workouts.html",
            {
                "request": request,
                "user": user,
                "exercises": exercises,
                "workouts": workouts,
                "error": "Duration must be between 1 and 600 minutes.",
                "success": None,
                "editing": log,
            },
        )

    from schemas import WorkoutUpdate

    crud.update_workout_log(db, log, WorkoutUpdate(exercise_id=exercise_id, duration=duration))
    return RedirectResponse("/workouts", status_code=303)


@router.post("/workouts/{log_id}/delete")
def delete_workout(log_id: int, request: Request, db: Session = Depends(get_db)):
    """Delete a workout log entry."""
    user = get_current_user(request, db)
    if not user:
        return RedirectResponse("/login", status_code=303)

    log = crud.get_workout_log(db, log_id, user.id)
    if log:
        crud.delete_workout_log(db, log)

    return RedirectResponse("/workouts", status_code=303)
