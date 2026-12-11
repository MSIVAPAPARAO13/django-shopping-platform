# django-shopping-platform

A small Django application for managing and viewing items.

## Setup

From the workspace root, create and activate a virtual environment, then install dependencies:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## Run locally

Run these commands from the workspace root:

```powershell
python manage.py migrate
python manage.py runserver
```

For deployments, set a private `DJANGO_SECRET_KEY` environment variable. The fallback in
`config/settings.py` is only for local development.

## Project layout

- `manage.py` — Django command line entry point
- `config/` — settings, URL routes, and ASGI/WSGI entry points
- `myapp/` — application code, migrations, and templates
- `db.sqlite3` — local development database created by migrations; it is not committed

