# CodeAlpha Event Registration System

A beginner-friendly Django backend API for managing events and attendee registrations. This project was built for CodeAlpha Backend Development Task 2.

## Tech Stack

- Python
- Django
- Django REST Framework
- SQLite
- pytest
- pytest-django
- Django Admin

## Setup

Use the existing virtual environment in this folder.

```bash
source .venv/bin/activate
```

Apply database migrations:

```bash
python manage.py migrate
```

## Run the Server

```bash
python manage.py runserver
```

The API will be available at:

```text
http://127.0.0.1:8000/api/
```

## Run Tests

```bash
pytest
```

## API Endpoints

| Method | Endpoint | Description |
| --- | --- | --- |
| GET | `/api/health/` | Check that the API is running |
| GET | `/api/events/` | List events |
| GET | `/api/events/<id>/` | Get event details |
| POST | `/api/registrations/` | Register for an event |
| GET | `/api/registrations/` | List registrations |
| GET | `/api/registrations/<id>/` | Get registration details |
| DELETE | `/api/registrations/<id>/` | Cancel a registration |

## Registration Rules

- `full_name`, `email`, and `event` are required.
- The event must exist.
- The same email cannot have more than one active registration for the same event.
- Registration is blocked when the event capacity is full.
- Deleting a registration changes its status to `cancelled`; it does not remove the row from the database.

## Sample Curl Commands

Health check:

```bash
curl http://127.0.0.1:8000/api/health/
```

List events:

```bash
curl http://127.0.0.1:8000/api/events/
```

Get one event:

```bash
curl http://127.0.0.1:8000/api/events/1/
```

Create a registration:

```bash
curl -X POST http://127.0.0.1:8000/api/registrations/ \
  -H "Content-Type: application/json" \
  -d '{"event": 1, "full_name": "Mona Ali", "email": "mona@example.com"}'
```

List registrations:

```bash
curl http://127.0.0.1:8000/api/registrations/
```

Get one registration:

```bash
curl http://127.0.0.1:8000/api/registrations/1/
```

Cancel a registration:

```bash
curl -X DELETE http://127.0.0.1:8000/api/registrations/1/
```

## Django Admin

Create a superuser if you want to manage events and registrations through Django Admin:

```bash
python manage.py createsuperuser
```

Then open:

```text
http://127.0.0.1:8000/admin/
```
