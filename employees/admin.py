from django.contrib import admin
from .models import Employee


@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "first_name",
        "last_name",
        "email",
        "department",
        "salary",
        "is_active",
    )

    list_filter = ("department", "is_active")
    search_fields = ("first_name", "last_name", "email")
    ordering = ("last_name", "first_name")
