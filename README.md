# Gym Calorie Tracker

A simple, resume-friendly web application for tracking gym workouts and meals. Built with **Python**, **FastAPI**, and **SQLite** to demonstrate backend development, database operations, REST APIs, authentication, and frontend integration.

![Python](https://img.shields.io/badge/Python-3.10+-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-0.115-green)
![SQLite](https://img.shields.io/badge/SQLite-3-lightgrey)

---

## Project Overview

Gym Calorie Tracker helps users monitor their daily fitness activity by logging workouts and meals. The app automatically calculates calories burned and consumed, displays daily statistics on a dashboard, and lets users manage their workout and meal history.

This project is designed to be **beginner-friendly** — every file is small, well-commented, and easy to understand after reading once.

---

## Features

- **User Authentication** — Register, login, and logout with hashed passwords
- **Exercise Database** — 10 pre-loaded exercises with calorie burn rates
- **Workout Logging** — Log workouts with automatic calorie calculation
- **Meal Database** — 9 pre-loaded meals with calorie values
- **Meal Logging** — Log meals with automatic calorie calculation
- **Dashboard** — Today's calories burned, consumed, net calories, and totals
- **Workout History** — View, edit, and delete workout records
- **Meal History** — View, edit, and delete meal records
- **Profile Page** — Update age, height, and weight
- **REST API** — JSON endpoints for exercises, meals, and dashboard stats

---

## Technologies Used

| Technology | Purpose |
|---|---|
| Python 3 | Backend programming language |
| FastAPI | Web framework and REST API |
| SQLAlchemy | ORM for database operations |
| SQLite | Lightweight file-based database |
| Jinja2 | HTML template rendering |
| Passlib + bcrypt | Password hashing |
| HTML / CSS / JS | Frontend (no frameworks) |

---

## Folder Structure

```
gym-calorie-tracker/
└── backend/
    ├── main.py              # Application entry point
    ├── database.py          # Database configuration
    ├── models.py            # SQLAlchemy table models
    ├── schemas.py           # Pydantic validation schemas
    ├── auth.py              # Authentication helpers
    ├── crud.py              # Database CRUD operations
    ├── routers/
    │   ├── users.py         # Register, login, profile routes
    │   ├── workouts.py      # Workout logging routes
    │   └── meals.py         # Meal logging routes
    ├── static/
    │   ├── style.css        # Application styles
    │   └── script.js        # Minimal JavaScript
    ├── templates/
    │   ├── base.html        # Layout with navigation
    │   ├── login.html
    │   ├── register.html
    │   ├── dashboard.html
    │   ├── workouts.html
    │   ├── meals.html
    │   ├── history.html
    │   └── profile.html
    ├── gym.db               # SQLite database (auto-created)
    ├── requirements.txt     # Python dependencies
    └── README.md
```

---

## Database Schema

### Users
| Column | Type | Description |
|---|---|---|
| id | Integer | Primary key |
| name | String | Full name |
| email | String | Unique email |
| password | String | Hashed password |
| age | Integer | User's age |
| gender | String | Male / Female / Other |
| height | Float | Height in cm |
| weight | Float | Weight in kg |
| created_at | DateTime | Account creation date |

### Exercises
| Column | Type | Description |
|---|---|---|
| id | Integer | Primary key |
| name | String | Exercise name |
| category | String | Cardio / Strength |
| calories_per_minute | Float | Calorie burn rate |

### Meals
| Column | Type | Description |
|---|---|---|
| id | Integer | Primary key |
| name | String | Meal name |
| calories_per_serving | Float | Calories per serving |

### WorkoutLogs
| Column | Type | Description |
|---|---|---|
| id | Integer | Primary key |
| user_id | Integer | Foreign key → Users |
| exercise_id | Integer | Foreign key → Exercises |
| duration | Integer | Duration in minutes |
| calories_burned | Float | Auto-calculated |
| workout_date | Date | Date of workout |

### MealLogs
| Column | Type | Description |
|---|---|---|
| id | Integer | Primary key |
| user_id | Integer | Foreign key → Users |
| meal_id | Integer | Foreign key → Meals |
| servings | Float | Number of servings |
| calories_consumed | Float | Auto-calculated |
| meal_date | Date | Date of meal |

---

## Installation Steps

### Prerequisites
- Python 3.10 or higher
- pip (Python package manager)

### Setup

1. **Clone or download the project:**
   ```bash
   cd gym-calorie-tracker/backend
   ```

2. **Create a virtual environment (recommended):**
   ```bash
   python3 -m venv venv
   source venv/bin/activate        # macOS / Linux
   # venv\Scripts\activate       # Windows
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

---

## How to Run

Start the development server:

```bash
uvicorn main:app --reload
```

Open your browser and go to: **http://127.0.0.1:8000**

- The database (`gym.db`) is created automatically on first run
- Default exercises and meals are inserted automatically
- Register a new account to get started

---

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Redirect to login or dashboard |
| GET | `/register` | Registration page |
| POST | `/register` | Create new account |
| GET | `/login` | Login page |
| POST | `/login` | Authenticate user |
| GET | `/logout` | End session |
| GET | `/dashboard` | Dashboard with today's stats |
| GET | `/workouts` | Workout logging page |
| POST | `/workouts` | Log a new workout |
| GET | `/workouts/{id}/edit` | Edit workout form |
| POST | `/workouts/{id}/edit` | Update workout |
| POST | `/workouts/{id}/delete` | Delete workout |
| GET | `/meals` | Meal logging page |
| POST | `/meals` | Log a new meal |
| GET | `/meals/{id}/edit` | Edit meal form |
| POST | `/meals/{id}/edit` | Update meal |
| POST | `/meals/{id}/delete` | Delete meal |
| GET | `/history` | Combined workout & meal history |
| GET | `/profile` | Profile page |
| POST | `/profile` | Update profile |
| GET | `/api/exercises` | List all exercises (JSON) |
| GET | `/api/meals` | List all meals (JSON) |
| GET | `/api/dashboard` | Dashboard stats (JSON) |

Interactive API docs available at: **http://127.0.0.1:8000/docs**

---

## Future Improvements

- Weekly and monthly calorie trend charts
- Custom exercise and meal creation by users
- BMI calculator on profile page
- Calorie goal setting with progress tracking
- Export workout/meal history to CSV
- Password reset via email
- Dark mode toggle
- Unit conversion (kg/lbs, cm/ft)

---

## License

This project is open source and available for educational and portfolio use.
