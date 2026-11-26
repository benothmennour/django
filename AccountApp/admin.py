from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import Doctor, Patient, Specialty, User


admin.site.register(User, UserAdmin)


@admin.register(Specialty)
class SpecialtyAdmin(admin.ModelAdmin):
    list_display = ("name", "created_at", "updated_at")
    search_fields = ("name",)
    ordering = ("name",)


@admin.register(Doctor)
class DoctorAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (
        (
            "Doctor details",
            {"fields": ("license_number", "phone", "specialities")},
        ),
        ("Record dates", {"fields": ("created_at", "updated_at")}),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        (
            "Doctor details",
            {
                "classes": ("wide",),
                "fields": ("license_number", "phone", "specialities"),
            },
        ),
    )
    readonly_fields = ("created_at", "updated_at")
    list_display = ("username", "first_name", "last_name", "license_number", "phone")
    search_fields = ("username", "first_name", "last_name", "license_number")
    ordering = ("username",)


@admin.register(Patient)
class PatientAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (
        (
            "Patient details",
            {"fields": ("national_id", "phone", "birth_date")},
        ),
        ("Record dates", {"fields": ("created_at", "updated_at")}),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        (
            "Patient details",
            {
                "classes": ("wide",),
                "fields": ("national_id", "phone", "birth_date"),
            },
        ),
    )
    readonly_fields = ("created_at", "updated_at")
    list_display = ("username", "first_name", "last_name", "national_id", "phone")
    search_fields = ("username", "first_name", "last_name", "national_id")
    ordering = ("username",)
