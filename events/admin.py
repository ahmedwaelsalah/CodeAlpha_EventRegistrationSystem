from django.contrib import admin

from .models import Event, Registration


@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ("title", "location", "start_time", "end_time", "capacity", "created_at")
    list_filter = ("start_time", "location")
    search_fields = ("title", "description", "location")
    ordering = ("start_time",)


@admin.register(Registration)
class RegistrationAdmin(admin.ModelAdmin):
    list_display = ("full_name", "email", "event", "status", "registered_at")
    list_filter = ("status", "event")
    search_fields = ("full_name", "email", "event__title")
    ordering = ("-registered_at",)
