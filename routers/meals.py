"""
Meal logging and history routes.
Handles creating, viewing, editing, and deleting meal logs.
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


@router.get("/meals", response_class=HTMLResponse)
def meals_page(request: Request, db: Session = Depends(get_db)):
    """Show meal logging form and meal history."""
    user = get_current_user(request, db)
    if not user:
        return RedirectResponse("/login", status_code=303)

    meals = crud.get_all_meals(db)
    meal_logs = crud.get_user_meals(db, user.id)

    return templates.TemplateResponse(
        "meals.html",
        {
            "request": request,
            "user": user,
            "meals": meals,
            "meal_logs": meal_logs,
            "error": None,
            "success": None,
            "editing": None,
        },
    )


@router.post("/meals")
def log_meal(
    request: Request,
    meal_id: int = Form(...),
    servings: float = Form(...),
    db: Session = Depends(get_db),
):
    """Log a new meal entry."""
    user = get_current_user(request, db)
    if not user:
        return RedirectResponse("/login", status_code=303)

    meals = crud.get_all_meals(db)
    meal_logs = crud.get_user_meals(db, user.id)

    if servings <= 0 or servings > 50:
        return templates.TemplateResponse(
            "meals.html",
            {
                "request": request,
                "user": user,
                "meals": meals,
                "meal_logs": meal_logs,
                "error": "Servings must be between 0.1 and 50.",
                "success": None,
                "editing": None,
            },
        )

    from schemas import MealCreate

    log = crud.create_meal_log(db, user.id, MealCreate(meal_id=meal_id, servings=servings))

    if log is None:
        return templates.TemplateResponse(
            "meals.html",
            {
                "request": request,
                "user": user,
                "meals": meals,
                "meal_logs": meal_logs,
                "error": "Invalid meal selected.",
                "success": None,
                "editing": None,
            },
        )

    return RedirectResponse("/meals", status_code=303)


@router.get("/meals/{log_id}/edit", response_class=HTMLResponse)
def edit_meal_page(log_id: int, request: Request, db: Session = Depends(get_db)):
    """Show the edit form for a specific meal log."""
    user = get_current_user(request, db)
    if not user:
        return RedirectResponse("/login", status_code=303)

    log = crud.get_meal_log(db, log_id, user.id)
    if not log:
        return RedirectResponse("/meals", status_code=303)

    meals = crud.get_all_meals(db)
    meal_logs = crud.get_user_meals(db, user.id)

    return templates.TemplateResponse(
        "meals.html",
        {
            "request": request,
            "user": user,
            "meals": meals,
            "meal_logs": meal_logs,
            "error": None,
            "success": None,
            "editing": log,
        },
    )


@router.post("/meals/{log_id}/edit")
def update_meal(
    log_id: int,
    request: Request,
    meal_id: int = Form(...),
    servings: float = Form(...),
    db: Session = Depends(get_db),
):
    """Update an existing meal log."""
    user = get_current_user(request, db)
    if not user:
        return RedirectResponse("/login", status_code=303)

    log = crud.get_meal_log(db, log_id, user.id)
    meals = crud.get_all_meals(db)
    meal_logs = crud.get_user_meals(db, user.id)

    if not log:
        return RedirectResponse("/meals", status_code=303)

    if servings <= 0 or servings > 50:
        return templates.TemplateResponse(
            "meals.html",
            {
                "request": request,
                "user": user,
                "meals": meals,
                "meal_logs": meal_logs,
                "error": "Servings must be between 0.1 and 50.",
                "success": None,
                "editing": log,
            },
        )

    from schemas import MealUpdate

    crud.update_meal_log(db, log, MealUpdate(meal_id=meal_id, servings=servings))
    return RedirectResponse("/meals", status_code=303)


@router.post("/meals/{log_id}/delete")
def delete_meal(log_id: int, request: Request, db: Session = Depends(get_db)):
    """Delete a meal log entry."""
    user = get_current_user(request, db)
    if not user:
        return RedirectResponse("/login", status_code=303)

    log = crud.get_meal_log(db, log_id, user.id)
    if log:
        crud.delete_meal_log(db, log)

    return RedirectResponse("/meals", status_code=303)
