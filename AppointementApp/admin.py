from django.contrib import admin
from django.utils import timezone

from .models import Appointment


@admin.action(description="Confirmer les rendez-vous sélectionnés")
def confirmed_appointment(modeladmin, request, queryset):
    updated_count = queryset.update(
        status=Appointment.Status.CONFIRMED,
        updated_at=timezone.now(),
    )
    modeladmin.message_user(
        request,
        f"{updated_count} rendez-vous confirmé(s).",
    )


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    actions = (confirmed_appointment,)
    list_display = (
        "appointment_date",
        "doctor",
        "patient",
        "status",
        "duration_minutes",
    )
    list_filter = ("status", "appointment_date")
    date_hierarchy = "appointment_date"
    search_fields = ("doctor__username", "patient__username", "reason")
    ordering = ("appointment_date",)
    list_per_page = 25
    list_select_related = ("doctor", "patient")
    readonly_fields = ("created_at", "updated_at")
    fieldsets = (
        (
            "Appointment",
            {"fields": ("reason", "status", "prescription")},
        ),
        (
            "Date + Duration",
            {"fields": ("appointment_date", "duration_minutes")},
        ),
        ("Doctor", {"fields": ("doctor",)}),
        ("Patient", {"fields": ("patient",)}),
        (
            "Planification",
            {"fields": ("created_at", "updated_at")},
        ),
    )
