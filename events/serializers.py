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

        has_active_registration = Registration.objects.filter(
            event=event,
            email__iexact=email,
            status=Registration.ACTIVE,
        ).exists()
        if has_active_registration:
            raise serializers.ValidationError(
                {"email": "This email already has an active registration for this event."}
            )

        active_registration_count = Registration.objects.filter(
            event=event,
            status=Registration.ACTIVE,
        ).count()
        if active_registration_count >= event.capacity:
            raise serializers.ValidationError({"event": "This event is full."})

        return attrs
