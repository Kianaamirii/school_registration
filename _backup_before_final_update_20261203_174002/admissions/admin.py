from django.contrib import admin
from .models import Student, Application


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):

    list_display = (
        "first_name",
        "last_name",
        "guardian",
        "date_of_birth",
    )

    search_fields = (
        "first_name",
        "last_name",
        "guardian__username",
    )


@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):

    list_display = (
        "student",
        "grade",
        "academic_year",
        "status",
        "submitted_at",
    )

    list_filter = (
        "status",
        "academic_year",
        "grade",
    )

    search_fields = (
        "student__first_name",
        "student__last_name",
    )

    list_editable = ("status",)
