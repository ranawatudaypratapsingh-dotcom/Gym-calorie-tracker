"""
User authentication and profile routes.
Handles register, login, logout, and profile updates.
"""

from fastapi import APIRouter, Request, Form, Depends
from fastapi.responses import RedirectResponse, HTMLResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session

from database import get_db
from auth import verify_password, login_user, logout_user, get_current_user, require_login
import crud

router = APIRouter()
templates = Jinja2Templates(directory="templates")


@router.get("/register", response_class=HTMLResponse)
def register_page(request: Request, db: Session = Depends(get_db)):
    """Show the registration form."""
    # Redirect to dashboard if already logged in
    if get_current_user(request, db):
        return RedirectResponse("/dashboard", status_code=303)
    return templates.TemplateResponse("register.html", {"request": request, "error": None})


@router.post("/register")
def register(
    request: Request,
    name: str = Form(...),
    email: str = Form(...),
    password: str = Form(...),
    age: int = Form(...),
    gender: str = Form(...),
    height: float = Form(...),
    weight: float = Form(...),
    db: Session = Depends(get_db),
):
    """Create a new user account."""
    # Check if email is already taken
    if crud.get_user_by_email(db, email):
        return templates.TemplateResponse(
            "register.html",
            {"request": request, "error": "Email already registered. Please log in."},
        )

    # Basic validation
    if len(password) < 6:
        return templates.TemplateResponse(
            "register.html",
            {"request": request, "error": "Password must be at least 6 characters."},
        )

    if age < 10 or age > 120:
        return templates.TemplateResponse(
            "register.html",
            {"request": request, "error": "Please enter a valid age (10-120)."},
        )

    from schemas import UserRegister

    user_data = UserRegister(
        name=name,
        email=email,
        password=password,
        age=age,
        gender=gender,
        height=height,
        weight=weight,
    )

    user = crud.create_user(db, user_data)
    login_user(request, user.id)
    return RedirectResponse("/dashboard", status_code=303)


@router.get("/login", response_class=HTMLResponse)
def login_page(request: Request, db: Session = Depends(get_db)):
    """Show the login form."""
    if get_current_user(request, db):
        return RedirectResponse("/dashboard", status_code=303)
    return templates.TemplateResponse("login.html", {"request": request, "error": None})


@router.post("/login")
def login(
    request: Request,
    email: str = Form(...),
    password: str = Form(...),
    db: Session = Depends(get_db),
):
    """Authenticate user and start a session."""
    user = crud.get_user_by_email(db, email)

    if not user or not verify_password(password, user.password):
        return templates.TemplateResponse(
            "login.html",
            {"request": request, "error": "Invalid email or password."},
        )

    login_user(request, user.id)
    return RedirectResponse("/dashboard", status_code=303)


@router.get("/logout")
def logout(request: Request):
    """End the user session."""
    logout_user(request)
    return RedirectResponse("/login", status_code=303)


@router.get("/profile", response_class=HTMLResponse)
def profile_page(request: Request, db: Session = Depends(get_db)):
    """Show the profile page with current user data."""
    user = get_current_user(request, db)
    if not user:
        return RedirectResponse("/login", status_code=303)

    return templates.TemplateResponse(
        "profile.html",
        {"request": request, "user": user, "error": None, "success": None},
    )


@router.post("/profile")
def update_profile(
    request: Request,
    age: int = Form(...),
    height: float = Form(...),
    weight: float = Form(...),
    db: Session = Depends(get_db),
):
    """Update the user's profile information."""
    user = get_current_user(request, db)
    if not user:
        return RedirectResponse("/login", status_code=303)

    if age < 10 or age > 120 or height <= 0 or weight <= 0:
        return templates.TemplateResponse(
            "profile.html",
            {
                "request": request,
                "user": user,
                "error": "Please enter valid values for age, height, and weight.",
                "success": None,
            },
        )

    from schemas import ProfileUpdate

    crud.update_profile(db, user, ProfileUpdate(age=age, height=height, weight=weight))

    return templates.TemplateResponse(
        "profile.html",
        {
            "request": request,
            "user": user,
            "error": None,
            "success": "Profile updated successfully!",
        },
    )
