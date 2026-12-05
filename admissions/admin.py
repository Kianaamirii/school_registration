import csv
from django.contrib import admin
from django.http import HttpResponse
from .models import Application, Student


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ("first_name", "last_name", "guardian", "date_of_birth")
    search_fields = ("first_name", "last_name", "guardian__username")
    list_select_related = ("guardian",)


@admin.action(description="Export selected applications to CSV")
def export_applications_csv(modeladmin, request, queryset):
    response = HttpResponse(content_type="text/csv; charset=utf-8")
    response["Content-Disposition"] = 'attachment; filename="applications.csv"'
    response.write("\ufeff")
    writer = csv.writer(response)
    writer.writerow(["Student", "Grade", "Academic year", "Status", "Submitted at"])
    for app in queryset.select_related("student", "grade", "academic_year"):
        writer.writerow([
            str(app.student), str(app.grade), str(app.academic_year),
            app.get_status_display(), app.submitted_at.isoformat(),
        ])
    return response


@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
    list_display = (
        "student", "grade", "academic_year", "status", "submitted_at"
    )
    list_filter = ("status", "academic_year", "grade")
    search_fields = (
        "student__first_name", "student__last_name", "student__guardian__username"
    )
    list_select_related = ("student", "grade", "academic_year")
    list_editable = ("status",)
    readonly_fields = ("submitted_at",)
    actions = (export_applications_csv,)
