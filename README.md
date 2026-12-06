
# Gym Workout Tracker

CSE 412 | Group 14 | Arizona State University

A web application for creating workouts, recording exercises and sets, and viewing workout history. Built using Python, Flask, PostgreSQL, HTML, and CSS.

## Setup Instructions

### 1. Clone the Repository

```bash
git clone https://github.com/nttoma/gym-workout-tracker.git
cd gym-workout-tracker
```

### 2. Set Up Python

Run the following in PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

### 3. Set Up the Database

Create a PostgreSQL database named `gym_workout_tracker`.

If you already have the populated Phase 2 database, you can reuse it. Otherwise, run the schema and population scripts and import `setlog.csv` using a semicolon delimiter with the header option enabled.

Run the following SQL query to configure the four demo account passwords:

```sql
UPDATE Users
SET u_password = '$2b$12$joCcoBd0PTXYm4JxHU0.i.91HzrtTT2tNyCB5BL3VSeZ7tHWbCKjO'
WHERE u_user_id IN (1, 2, 3, 4);
```

Only run this on the demo database.

### 4. Configure Database Credentials

Run these commands in PowerShell:

```powershell
$env:DB_USER = "postgres"
$env:DB_PASSWORD = Read-Host "PostgreSQL password"
```

Replace `postgres` with your PostgreSQL username if necessary.

The default database name is `gym_workout_tracker`, using localhost and port 5432.

Do not commit your database password to GitHub.

### 5. Run the Application

```powershell
python app.py
```

Open http://127.0.0.1:5000 in your browser.

## Demo Accounts

All four accounts use the password `GymDemo2026!`.

| Name | Email |
| --- | --- |
| John Smith | john.smith@gmail.com |
| Jordan Air | jordan.air@gmail.com |
| Sam Witwicky | sam.witwicky@yahoo.com |
| Taylor Swift | tswift@asu.edu |

## Application Routes

| Route | Purpose |
| --- | --- |
| /login | Login |
| /logout | Logout (POST) |
| /dashboard | Dashboard |
| /history | Workout history |
| /add_workout | Create workouts |
| /add_set | Record exercise sets |
| /workout/<workout_id> | Workout details |
| /workout/<workout_id>/set/update | Update a set (POST) |
| /workout/<workout_id>/set/delete | Delete a set (POST) |

## Development Guidelines

- Pull the latest changes before starting work.
- Use `get_db_connection()` from `db.py`.
- Use `session["user_id"]` for the logged-in user.
- Use `session["user_name"]` to display their name.
- Always verify workout ownership before accessing or modifying data.
- Use parameterized SQL queries.
- Store HTML in `templates/` and CSS in `static/`.
- Do not commit passwords, secret keys, or `.venv`.
- Test changes before committing and pushing.

## UI Theme

- Background: `#101318`
- Cards and navigation: `#1b2028`
- Borders: `#303640`
- Green accent: `#4ade80`
- Secondary text: `#9ca3af`
- Primary text: `#f3f4f6`
- Font: Arial

## Project Status

- [x] Database connection
- [x] Login and logout
- [x] Workout history
- [x] Create workouts
- [x] Add exercises and sets
- [x] User data isolation
- [ ] Dashboard
- [x] Workout details
- [x] Update and delete operations
- [ ] Final integration testing
