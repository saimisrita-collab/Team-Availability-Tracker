# Pulseboard — Team Availability Tracker

Professional team presence dashboard. Availability is persisted as a database boolean, and every real status transition is recorded in an audit timeline.

## Features
- Team directory with seeded demo teammates, roles, departments and status messages
- Availability switch with optimistic UI and rollback if the API fails
- SQLite persistence through SQLAlchemy
- Audit event timeline for every status transition
- Summary metrics and availability percentage
- Search by name, role or email; filter by department and status
- Responsive dashboard, API validation and rate limiting

## Run on Windows / VS Code
```powershell
py -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
python run.py
```
Open http://127.0.0.1:5000. If the environment is already active, skip activation.

## API
- `GET /api/members?q=&team=all&availability=all`
- `PATCH /api/members/<id>/availability` with JSON `{"is_available": false}`
- `GET /api/teams`
- `GET /api/summary`
- `GET /api/activity`

## Tests
```bash
pytest -q
```

## Production roadmap
This demo is a single-workspace sample, not an authenticated multi-tenant system. For production add login, role-based authorization, per-team access control, CSRF protection where cookie sessions are used, PostgreSQL, schema migrations, Redis-backed rate limiting, logging and a production WSGI server.
