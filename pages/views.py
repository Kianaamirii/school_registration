from django.shortcuts import render
from academics.models import AcademicYear, GradeLevel
from admissions.models import Application


def home(request):
    active_year = AcademicYear.objects.filter(is_active=True).first()
    grades = list(GradeLevel.objects.order_by("number"))
    approved_counts = {}

    if active_year:
        from django.db.models import Count
        counts = (
            Application.objects.filter(
                academic_year=active_year,
                status=Application.Status.APPROVED,
            )
            .values("grade_id")
            .annotate(total=Count("id"))
        )
        approved_counts = {item["grade_id"]: item["total"] for item in counts}

    for grade in grades:
        grade.available_seats = max(
            0, grade.capacity - approved_counts.get(grade.id, 0)
        )

    return render(request, "pages/home.html", {
        "grades": grades,
        "active_year": active_year,
    })


def about(request):
    return render(request, "pages/about.html")


def guide(request):
    return render(request, "pages/guide.html")
