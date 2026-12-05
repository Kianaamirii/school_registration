from django.shortcuts import render
from academics.models import GradeLevel, AcademicYear


def home(request):

    grades = GradeLevel.objects.all().order_by("number")

    active_year = AcademicYear.objects.filter(
        is_active=True
    ).first()

    context = {
        "grades": grades,
        "active_year": active_year,
    }

    return render(request, "pages/home.html", context)
