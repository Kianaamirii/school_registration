from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.db import transaction

from academics.models import AcademicYear
from .forms import StudentRegistrationForm
from .models import Student, Application


@login_required
def student_registration(request):

    active_year = AcademicYear.objects.filter(
        is_active=True
    ).first()

    form = StudentRegistrationForm(
        request.POST or None
    )

    if active_year and request.method == "POST":

        if form.is_valid():

            with transaction.atomic():

                data = form.cleaned_data

                student = Student.objects.filter(
                    guardian=request.user,
                    first_name__iexact=data["first_name"],
                    last_name__iexact=data["last_name"],
                    date_of_birth=data["date_of_birth"],
                ).first()

                if student is None:
                    student = form.save(commit=False)
                    student.guardian = request.user
                    student.save()

                application, created = (
                    Application.objects.get_or_create(
                        student=student,
                        academic_year=active_year,
                        defaults={
                            "grade": data["grade"],
                        }
                    )
                )

            if created:
                return redirect("accounts:dashboard")

            form.add_error(
                None,
                "An application already exists for "
                "this student and academic year."
            )

    return render(
        request,
        "admissions/student_registration.html",
        {
            "form": form,
            "active_year": active_year,
        }
    )

# Create your views here.
