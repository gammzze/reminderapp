# 🔔 Reminder App

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white)
![Tailwind CSS](https://img.shields.io/badge/Tailwind_CSS-38B2AC?logo=tailwind-css&logoColor=white)
![Flutter](https://img.shields.io/badge/Flutter-02569B?logo=flutter&logoColor=white)
![PWA](https://img.shields.io/badge/PWA-5A0FC8?logo=pwa&logoColor=white)

A reminder application with a FastAPI backend and two clients: a browser app that can be installed as a PWA and sends native desktop notifications, and a Flutter app. Built as a learning project to practise REST API design, token-based request flow and cross-platform clients.

## Features

- **Accounts:** Register (`/register`) and log in (`/login`) using FastAPI's OAuth2 password flow. Each user only sees their own reminders.
- **Time-based reminders:** Create reminders with a title, description and minute-precision date and time (HTML5 `datetime-local`).
- **Desktop notifications:** The web client checks reminders periodically and shows a native notification through the browser Notification API when one is due.
- **Installable app:** A web app manifest lets the client be installed as a standalone desktop window (PWA).
- **Flutter client:** A second client with login and reminder list screens, talking to the same API.
- **One-click start:** `baslat.bat` starts the API and opens the web client on Windows.

## Architecture

```text
┌────────────────────────┐      ┌────────────────────────┐
│ Web client             │      │ Flutter client         │
│ index.html, Tailwind   │      │ frontend/lib/main.dart │
└───────────┬────────────┘      └───────────┬────────────┘
            │      HTTP + Bearer token      │
            └───────────────┬───────────────┘
                            ▼
                ┌───────────────────────┐
                │ FastAPI (main.py)     │
                │ /register  /login     │
                │ GET/POST /events/     │
                └───────────────────────┘
```

| Endpoint | Method | Description |
|---|---|---|
| `/register` | POST | Creates a user |
| `/login` | POST | Returns a bearer token (OAuth2 password form) |
| `/events/` | GET | Lists the current user's reminders |
| `/events/` | POST | Creates a reminder for the current user |

## Current limitations and roadmap

This is a learning project and the current version keeps things simple on purpose:

- Users and reminders are stored **in memory**, so they reset when the server restarts.
- Passwords are compared as plain text and the token is a simple placeholder, not a signed JWT.

The building blocks for the next version are already in the repository but not yet wired into `main.py`:

- [ ] `database.py` and `models.py`: SQL Server persistence with SQLAlchemy
- [ ] `hashing.py`: bcrypt password hashing with passlib
- [ ] `token_mimarisi.py`: signed JWT access tokens with expiry (the secret key moves to an environment variable)

## Getting started

**Requirements:** Python 3.10+, and Edge or Chrome for notifications and PWA install.

```bash
git clone https://github.com/gammzze/reminderapp.git
cd reminderapp
python -m venv venv
venv\Scripts\activate          # macOS/Linux: source venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload
```

The API runs at `http://127.0.0.1:8000` and its interactive docs at `http://127.0.0.1:8000/docs`.

Serve `index.html` with a local server (for example the VS Code Live Server extension on port 5500) and open it in the browser. On Windows, `baslat.bat` does both steps.

**Flutter client:** With the API running, start it from the `frontend` folder:

```bash
cd frontend
flutter pub get
flutter run
```

## Usage

1. Create an account on the **Sign Up** tab and log in.
2. Add a reminder with a title, description and date/time.
3. Allow notifications when the browser asks.
4. Optionally install the app from the install icon in the address bar.

## Tech stack

| Layer | Technology |
|---|---|
| Backend | Python, FastAPI, Uvicorn, Pydantic |
| Web client | HTML5, Tailwind CSS, JavaScript (Fetch API, Notification API) |
| Mobile/desktop client | Flutter, Dart (`http` package) |
| Tooling | Git, GitHub, Windows batch script |

## Author

**Gamze Ayar** · Information Systems Engineering, Kocaeli University · [GitHub](https://github.com/gammzze)
