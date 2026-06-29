from django.urls import path
from rest_framework.routers import SimpleRouter

from .views import EventViewSet, RegistrationViewSet, health_check

router = SimpleRouter()
router.register("events", EventViewSet, basename="event")
router.register("registrations", RegistrationViewSet, basename="registration")

urlpatterns = [
    path("health/", health_check, name="health-check"),
]

urlpatterns += router.urls
