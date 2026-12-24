# ParkNow

ParkNow is a multi-user 4-wheeler parking management system. Administrators create
and manage parking lots and spots, while users search for lots, reserve a spot,
park, and release it when they leave. The application provides role-based
dashboards, live spot availability, booking history, personal and platform-wide
analytics, and optional background jobs for email reminders and scheduled reports.

The project has two parts: a Flask REST API backend and a Vue 3 single-page
frontend that talks to it over JSON. It was built for the IIT Madras BS Modern
Application Development II (MAD-II) project.

## Features

Administrator

- Create, edit, and delete parking lots, with spots generated automatically.
- View every spot in a lot and its live status (available or occupied).
- Browse all registered users and all reservations across the platform.
- See platform analytics: revenue, occupancy, and reservations over time.

User

- Register and log in with a JWT-secured session.
- Search parking lots by location and reserve an available spot.
- Park and release a spot, with the cost calculated from the parked duration.
- View personal booking history and personal usage statistics.
- Update profile details and change the account password.

## Tech stack

- Backend: Python, Flask, Flask-SQLAlchemy, Flask-JWT-Extended, Flask-RESTful,
  Flask-Caching, Flask-Mail, SQLite.
- Async jobs (optional): Celery with a Redis broker for emails and scheduled reports.
- Frontend: Vue 3, Vue Router, Pinia, Axios, Chart.js, Bootstrap, and the
  MDB Vue UI Kit, built with Vite.

## Project structure

```
ParkNow/
  backend/
    app.py              Application factory and core routes
    model.py            Database models (User, ParkingLot, ParkingSpot, Reservation, LotReview)
    seed.py             Seeds an admin, demo users, and sample lots
    config.py           Configuration loaded from environment variables
    mail.py             Flask-Mail setup
    celery_app.py       Celery application
    celery_config.py    Celery beat schedule
    tasks.py            Background tasks (emails and reports)
    api/                REST endpoints (auth, parking, reservation, user, export, status)
    services/           Password hashing and other helpers
    utils/              Email templates and formatting helpers
    requirements.txt
    .env.example        Copy to .env and fill in your own values
  frontend/
    src/
      views/            Page components for auth, admin, and user areas
      components/       Shared layout (top bar, sidebar, footer)
      stores/           Pinia state (auth, parking, reservation)
      services/api.js   Axios instance pointed at the backend
      router/           Route definitions and guards
    package.json
  docs/                 Project report and screenshots
```

## Screenshots

Home

![Home](docs/screenshots/home.png)

Login and registration

![Login](docs/screenshots/login.png)
![Register](docs/screenshots/register.png)

Admin dashboard and parking lots

![Admin dashboard](docs/screenshots/admin-dashboard.png)
![Parking lots](docs/screenshots/admin-parking-lots.png)

Admin users and reservations

![Users](docs/screenshots/admin-users.png)
![Reservations](docs/screenshots/admin-reservations.png)

Admin analytics

![Admin statistics](docs/screenshots/admin-stats.png)

User dashboard and reservation

![User dashboard](docs/screenshots/user-dashboard.png)
![Reserve a spot](docs/screenshots/user-reserve.png)

User history and statistics

![History](docs/screenshots/user-history.png)
![User statistics](docs/screenshots/user-stats.png)

## Getting started

### Prerequisites

- Python 3.10 or newer
- Node.js 18 or newer

### 1. Backend

From the project root:

```bash
cd backend
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # macOS or Linux
pip install -r requirements.txt
```

Create your environment file and fill in the values:

```bash
copy .env.example .env       # Windows
# cp .env.example .env       # macOS or Linux
```

Seed the database with an admin, demo users, and sample parking lots:

```bash
python seed.py
```

Run the API:

```bash
python app.py
```

The backend starts on http://127.0.0.1:5000.

### 2. Frontend

In a second terminal, from the project root:

```bash
cd frontend
npm install
npm run dev
```

The frontend starts on http://127.0.0.1:5173. Open that address in your browser.

## Demo accounts

Created by `python seed.py`. Log in with the username and password.

| Role  | Username | Password      |
| ----- | -------- | ------------- |
| Admin | admin    | adminpassword |
| User  | john     | test123       |
| User  | jane     | test123       |

## Optional: background jobs

Email reminders and scheduled reports run through Celery with a Redis broker.
They are not required to use the application. To enable them, run Redis, set
`CACHE_TYPE=RedisCache` and the broker variables in `.env`, and start a worker
and beat scheduler:

```bash
cd backend
celery -A celery_app.celery worker --loglevel=info
celery -A celery_app.celery beat --loglevel=info
```

By default the app uses an in-process cache and runs without Redis.

## Notes

- Secrets (JWT key, mail credentials) are read from `backend/.env`, which is not
  committed. Use `backend/.env.example` as a template.
- The SQLite database is created locally by `seed.py` and is not committed.
