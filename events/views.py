from rest_framework import mixins, status, viewsets
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import Event, Registration
from .serializers import EventSerializer, RegistrationSerializer


@api_view(["GET"])
def health_check(request):
    return Response({"status": "ok"})


class EventViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Event.objects.all()
    serializer_class = EventSerializer


class RegistrationViewSet(
    mixins.CreateModelMixin,
    mixins.ListModelMixin,
    mixins.RetrieveModelMixin,
    mixins.DestroyModelMixin,
    viewsets.GenericViewSet,
):
    queryset = Registration.objects.select_related("event").all()
    serializer_class = RegistrationSerializer

    def destroy(self, request, *args, **kwargs):
        registration = self.get_object()
        registration.status = Registration.CANCELLED
        registration.save(update_fields=["status"])
        return Response(status=status.HTTP_204_NO_CONTENT)
