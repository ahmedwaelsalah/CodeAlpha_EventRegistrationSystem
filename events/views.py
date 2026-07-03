from rest_framework import mixins, status, viewsets
from rest_framework.decorators import api_view
from rest_framework.permissions import AllowAny, IsAdminUser
from rest_framework.response import Response

from .models import Event, Registration
from .serializers import EventSerializer, RegistrationSerializer


@api_view(["GET"])
def api_overview(request):
    return Response(
        {
            "project": "CodeAlpha Event Registration System",
            "description": "A backend API for managing events and event registrations.",
            "status": "running",
            "endpoints": {
                "health": "/api/health/",
                "events": "/api/events/",
                "registrations": "/api/registrations/",
                "admin": "/admin/",
            },
            "admin_panel_url": "/admin/",
        }
    )


@api_view(["GET"])
def health_check(request):
    return Response({"status": "ok"})


class EventViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Event.objects.all()
    serializer_class = EventSerializer
    permission_classes = [AllowAny]


class RegistrationViewSet(
    mixins.CreateModelMixin,
    mixins.ListModelMixin,
    mixins.RetrieveModelMixin,
    mixins.DestroyModelMixin,
    viewsets.GenericViewSet,
):
    queryset = Registration.objects.select_related("event").all()
    serializer_class = RegistrationSerializer

    def get_permissions(self):
        if self.action == "create":
            permission_classes = [AllowAny]
        else:
            permission_classes = [IsAdminUser]

        return [permission() for permission in permission_classes]

    def destroy(self, request, *args, **kwargs):
        registration = self.get_object()
        registration.status = Registration.CANCELLED
        registration.save(update_fields=["status"])
        return Response(status=status.HTTP_204_NO_CONTENT)
