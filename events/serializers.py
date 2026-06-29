from django.core.exceptions import ValidationError as DjangoValidationError
from rest_framework import serializers

from .models import Event, Registration


class EventSerializer(serializers.ModelSerializer):
    class Meta:
        model = Event
        fields = [
            "id",
            "title",
            "description",
            "location",
            "start_time",
            "end_time",
            "capacity",
            "created_at",
        ]
        read_only_fields = ["id", "created_at"]


class RegistrationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Registration
        fields = [
            "id",
            "event",
            "full_name",
            "email",
            "status",
            "registered_at",
        ]
        read_only_fields = ["id", "status", "registered_at"]
        validators = []

    def validate(self, attrs):
        event = attrs.get("event")
        email = attrs.get("email")

        if email:
            attrs["email"] = email.lower()

        if not event or not email:
            return attrs

        registration = Registration(
            event=event,
            full_name=attrs.get("full_name", ""),
            email=attrs["email"],
            status=Registration.ACTIVE,
        )
        try:
            registration.clean()
        except DjangoValidationError as error:
            raise serializers.ValidationError(error.message_dict)

        return attrs
