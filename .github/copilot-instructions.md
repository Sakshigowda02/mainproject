<!-- Copilot instructions for AI coding agents on this Django project -->
# Copilot instructions — mainproject (Django)

This file gives focused, actionable guidance for AI coding agents working in this repository.

1) Big picture
- Project type: Django web project (generated with Django 6.x). Key entrypoints: `manage.py`, `mainproject/settings.py`.
- Structure: top-level Django project at `mainproject/` with a nested project module `mainproject/` and multiple apps `app1`..`app8`.
- Routing: global URLs in `mainproject/urls.py`. Several apps are included under the same prefix `karthik/` (e.g. `path('karthik/', include('app1.urls'))`) — expect multiple app route files to share that prefix.
- Templates & static: templates live in `templates/` (configured in `TEMPLATES.DIRS`), static assets are in `static/` and referenced via `STATICFILES_DIRS`.
- DB: SQLite at `db.sqlite3` (default `django.db.backends.sqlite3`).

2) Immediate developer workflows (commands to use)
- Start dev server: `python manage.py runserver`
- Apply migrations: `python manage.py migrate`
- Create a superuser: `python manage.py createsuperuser`
- Collect static (not necessary for dev): `python manage.py collectstatic`

3) Project-specific conventions and patterns
- Views: apps use simple function-based views returning either `render(request, 'template.html')` (see `app1/views.py`) or `HttpResponse` (see `mainproject/views.py`). Prefer matching existing style when adding new views.
- URL design: `app*/urls.py` often define root paths (e.g. `path('', kkk, name='kkk')` in `app1/urls.py`). Because `mainproject/urls.py` includes many apps under the same `karthik/` prefix, watch for duplicate route names and overlapping paths.
- Templates: Use the repository-level `templates/` folder (e.g. `templates/index.html`, `templates/home.html`, `templates/index1.html`). When rendering from app views, call `render(request, 'home.html')` — don't assume `app/templates/` subfolders unless they already exist.
- Static files: CSS lives at `static/style.css` / `static/static.css`. Link templates accordingly or use Django `{% static %}` after adding `django.contrib.staticfiles` (already enabled).

4) Integration points & external dependencies
- Primary dependency: Django (project was generated with Django 6.0.1 according to settings header). There is no `requirements.txt` in the repo — ensure a venv and install `django` before running.
- No other explicit external services discovered in-code (no REST clients, Celery, or external APIs). If adding integrations, update `settings.py` and document credentials/ENV expectations.

5) Safety and config notes for agents
- `SECRET_KEY` and `DEBUG` are present in `mainproject/settings.py`. Do not commit changes that expose production secrets. When proposing production changes, call out required `ALLOWED_HOSTS`, secret management, and `DEBUG=False` steps.
- Database is local SQLite (`db.sqlite3`). Migrations must be run locally; avoid destructive DB commands without backup.

6) Examples agents can use (concrete file references)
- Add a new view that renders a template: edit `appX/views.py` and follow `app1/views.py` style: `return render(request, 'mytemplate.html')`.
- Add URL pattern: modify `appX/urls.py` with `path('myroute/', views.myview, name='myroute')`, then ensure `mainproject/urls.py` includes the app (note current pattern uses `path('karthik/', include(...))`).
- Inspect sample files: `manage.py`, `mainproject/settings.py`, `mainproject/urls.py`, `app1/views.py`, `app1/urls.py`, `templates/index.html`, `static/style.css`.

7) When to ask the human
- If a change affects deployment (settings, secret rotation, ALLOWED_HOSTS), ask a human before modifying.
- If routes conflict under `karthik/` or you need a new top-level path, confirm intended URL layout.

If anything above is unclear or you want additional guidance (tests, CI, or a requirements file), say so and I'll update this file.
