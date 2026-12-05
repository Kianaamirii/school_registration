from django.contrib import admin
from django.db import transaction
from .models import AcademicYear, GradeLevel


@admin.register(GradeLevel)
class GradeLevelAdmin(admin.ModelAdmin):
    list_display = ("number", "capacity")
    ordering = ("number",)


@admin.register(AcademicYear)
class AcademicYearAdmin(admin.ModelAdmin):
    list_display = ("name", "is_active")
    list_filter = ("is_active",)

    def save_model(self, request, obj, form, change):
        # Keep one active academic year for the project demo.
        with transaction.atomic():
            if obj.is_active:
                AcademicYear.objects.filter(is_active=True).exclude(
                    pk=obj.pk
                ).update(is_active=False)
            super().save_model(request, obj, form, change)
