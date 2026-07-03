import pytest
from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError
from django.utils import timezone
from rest_framework.test import APIClient

from .models import Event, Registration


@pytest.fixture
def api_client():
    return APIClient()


@pytest.fixture
def staff_user():
    return get_user_model().objects.create_user(
        username="staff",
        password="password",
        is_staff=True,
    )


@pytest.fixture
def staff_client(staff_user):
    client = APIClient()
    client.force_authenticate(user=staff_user)
    return client


@pytest.fixture
def event():
    return Event.objects.create(
        title="Backend Workshop",
        description="A beginner-friendly Django REST Framework workshop.",
        location="Online",
        start_time=timezone.now() + timezone.timedelta(days=1),
        end_time=timezone.now() + timezone.timedelta(days=1, hours=2),
        capacity=2,
    )


@pytest.mark.django_db
def test_event_end_time_must_be_after_start_time():
    start_time = timezone.now() + timezone.timedelta(days=1)
    event = Event(
        title="Invalid Schedule",
        description="End time cannot be before start time.",
        location="Online",
        start_time=start_time,
        end_time=start_time,
        capacity=10,
    )

    with pytest.raises(ValidationError) as error:
        event.full_clean()

    assert "end_time" in error.value.message_dict


@pytest.mark.django_db
def test_api_overview_endpoint(api_client):
    response = api_client.get("/")

    assert response.status_code == 200
    assert response.data["project"] == "CodeAlpha Event Registration System"
    assert response.data["status"] == "running"
    assert response.data["endpoints"]["health"] == "/api/health/"
    assert response.data["endpoints"]["admin"] == "/admin/"


@pytest.mark.django_db
def test_health_endpoint(api_client):
    response = api_client.get("/api/health/")

    assert response.status_code == 200
    assert response.data == {"status": "ok"}


@pytest.mark.django_db
def test_event_list(api_client, event):
    response = api_client.get("/api/events/")

    assert response.status_code == 200
    assert len(response.data) == 1
    assert response.data[0]["title"] == event.title


@pytest.mark.django_db
def test_event_detail(api_client, event):
    response = api_client.get(f"/api/events/{event.id}/")

    assert response.status_code == 200
    assert response.data["id"] == event.id
    assert response.data["title"] == event.title


@pytest.mark.django_db
def test_successful_registration(api_client, event):
    response = api_client.post(
        "/api/registrations/",
        {
            "event": event.id,
            "full_name": "Mona Ali",
            "email": "mona@example.com",
        },
        format="json",
    )

    assert response.status_code == 201
    assert response.data["status"] == Registration.ACTIVE
    assert Registration.objects.filter(event=event, email="mona@example.com").exists()


@pytest.mark.django_db
def test_registration_list_requires_staff(api_client, staff_client, event):
    Registration.objects.create(
        event=event,
        full_name="Mona Ali",
        email="mona@example.com",
    )

    response = api_client.get("/api/registrations/")

    assert response.status_code == 403

    staff_response = staff_client.get("/api/registrations/")

    assert staff_response.status_code == 200
    assert len(staff_response.data) == 1
    assert staff_response.data[0]["email"] == "mona@example.com"


@pytest.mark.django_db
def test_registration_detail_requires_staff(api_client, staff_client, event):
    registration = Registration.objects.create(
        event=event,
        full_name="Mona Ali",
        email="mona@example.com",
    )

    response = api_client.get(f"/api/registrations/{registration.id}/")

    assert response.status_code == 403

    staff_response = staff_client.get(f"/api/registrations/{registration.id}/")

    assert staff_response.status_code == 200
    assert staff_response.data["email"] == "mona@example.com"


@pytest.mark.django_db
def test_duplicate_registration_blocked(api_client, event):
    Registration.objects.create(
        event=event,
        full_name="Mona Ali",
        email="mona@example.com",
    )

    response = api_client.post(
        "/api/registrations/",
        {
            "event": event.id,
            "full_name": "Mona Ali",
            "email": "mona@example.com",
        },
        format="json",
    )

    assert response.status_code == 400
    assert "email" in response.data


@pytest.mark.django_db
def test_capacity_full_blocked(api_client, event):
    event.capacity = 1
    event.save(update_fields=["capacity"])
    Registration.objects.create(
        event=event,
        full_name="Mona Ali",
        email="mona@example.com",
    )

    response = api_client.post(
        "/api/registrations/",
        {
            "event": event.id,
            "full_name": "Omar Hassan",
            "email": "omar@example.com",
        },
        format="json",
    )

    assert response.status_code == 400
    assert "event" in response.data


@pytest.mark.django_db
def test_cancel_registration_requires_staff(api_client, staff_client, event):
    registration = Registration.objects.create(
        event=event,
        full_name="Mona Ali",
        email="mona@example.com",
    )

    response = api_client.delete(f"/api/registrations/{registration.id}/")
    registration.refresh_from_db()

    assert response.status_code == 403
    assert registration.status == Registration.ACTIVE

    staff_response = staff_client.delete(f"/api/registrations/{registration.id}/")
    registration.refresh_from_db()

    assert staff_response.status_code == 204
    assert registration.status == Registration.CANCELLED


@pytest.mark.django_db
def test_invalid_event_id(api_client):
    response = api_client.post(
        "/api/registrations/",
        {
            "event": 9999,
            "full_name": "Mona Ali",
            "email": "mona@example.com",
        },
        format="json",
    )

    assert response.status_code == 400
    assert "event" in response.data
