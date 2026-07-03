from django.core.exceptions import ValidationError
from django.core.validators import MinValueValidator
from django.db import models
from django.db.models import Q


class Event(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    location = models.CharField(max_length=255)
    start_time = models.DateTimeField()
    end_time = models.DateTimeField()
    capacity = models.PositiveIntegerField(validators=[MinValueValidator(1)])
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["start_time"]

    def __str__(self):
        return self.title

    def clean(self):
        if self.start_time and self.end_time and self.end_time <= self.start_time:
            raise ValidationError({"end_time": "End time must be after start time."})


class Registration(models.Model):
    ACTIVE = "active"
    CANCELLED = "cancelled"

    STATUS_CHOICES = [
        (ACTIVE, "Active"),
        (CANCELLED, "Cancelled"),
    ]

    event = models.ForeignKey(
        Event,
        related_name="registrations",
        on_delete=models.CASCADE,
    )
    full_name = models.CharField(max_length=150)
    email = models.EmailField()
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default=ACTIVE,
    )
    registered_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-registered_at"]
        constraints = [
            models.UniqueConstraint(
                fields=["event", "email"],
                condition=Q(status="active"),
                name="unique_active_registration_per_event_email",
            )
        ]

    def __str__(self):
        return f"{self.full_name} - {self.event.title}"

    def clean(self):
        errors = {}

        if self.email:
            self.email = self.email.lower()

        if self.status != self.ACTIVE or not self.event_id or not self.email:
            return

        duplicate_registrations = Registration.objects.filter(
            event_id=self.event_id,
            email__iexact=self.email,
            status=self.ACTIVE,
        )
        active_registrations = Registration.objects.filter(
            event_id=self.event_id,
            status=self.ACTIVE,
        )

        if self.pk:
            duplicate_registrations = duplicate_registrations.exclude(pk=self.pk)
            active_registrations = active_registrations.exclude(pk=self.pk)

        if duplicate_registrations.exists():
            errors["email"] = "This email already has an active registration for this event."

        if active_registrations.count() >= self.event.capacity:
            errors["event"] = "This event is full."

        if errors:
            raise ValidationError(errors)
