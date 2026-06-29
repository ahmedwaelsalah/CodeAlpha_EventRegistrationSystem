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
http://127.0.0.1:8000/
http://127.0.0.1:8000/api/
```

## Run Tests

```bash
pytest
```

## API Endpoints

| Method | Endpoint | Description |
| --- | --- | --- |
| GET | `/` | API overview with project links |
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

API overview:

```bash
curl http://127.0.0.1:8000/
```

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

## Optional Feature: Django Admin Panel for Event Organizers

The project includes a Django Admin panel so event organizers can manage the system without a custom frontend.

Create an admin user:

```bash
python manage.py createsuperuser
```

Start the development server:

```bash
python manage.py runserver
```

Open the admin panel:

```text
http://127.0.0.1:8000/admin/
```

Organizers can use the admin panel to:

- Create and edit events.
- View attendee registrations.
- Search and filter events and registrations.
- Cancel selected registrations using the admin action.

Admin validation also shows friendly errors for duplicate active registrations and full events.
