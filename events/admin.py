from django.contrib import admin

from .models import Event, Registration


@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ("title", "location", "start_time", "end_time", "capacity", "created_at")
    list_filter = ("start_time", "created_at")
    search_fields = ("title", "location")
    ordering = ("start_time",)


@admin.register(Registration)
class RegistrationAdmin(admin.ModelAdmin):
    list_display = ("full_name", "email", "event", "status", "registered_at")
    list_filter = ("status", "registered_at", "event")
    search_fields = ("full_name", "email", "event__title")
    ordering = ("-registered_at",)
    actions = ("cancel_selected_registrations",)

    @admin.action(description="Cancel selected registrations")
    def cancel_selected_registrations(self, request, queryset):
        updated_count = queryset.update(status=Registration.CANCELLED)
        self.message_user(request, f"{updated_count} registration(s) cancelled.")
