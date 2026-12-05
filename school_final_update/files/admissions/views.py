from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.shortcuts import get_object_or_404, redirect, render
from academics.models import AcademicYear
from .forms import StudentRegistrationForm
from .models import Application, Student


@login_required
def student_registration(request):
    if request.user.is_staff:
        return redirect("admin:index")

    active_year = AcademicYear.objects.filter(is_active=True).first()
    form = StudentRegistrationForm(request.POST or None)

    if active_year and request.method == "POST" and form.is_valid():
        data = form.cleaned_data
        with transaction.atomic():
            student = Student.objects.filter(
                guardian=request.user,
                first_name__iexact=data["first_name"].strip(),
                last_name__iexact=data["last_name"].strip(),
                date_of_birth=data["date_of_birth"],
            ).first()

            if student is None:
                student = form.save(commit=False)
                student.guardian = request.user
                student.save()

            application, created = Application.objects.get_or_create(
                student=student,
                academic_year=active_year,
                defaults={"grade": data["grade"]},
            )

        if created:
            messages.success(request, "Application submitted successfully.")
            return redirect("admissions:detail", pk=application.pk)

        form.add_error(
            None,
            "An application already exists for this student and academic year."
        )

    return render(request, "admissions/student_registration.html", {
        "form": form,
        "active_year": active_year,
    })


@login_required
def application_detail(request, pk):
    if request.user.is_staff:
        return redirect("admin:index")

    application = get_object_or_404(
        Application.objects.select_related("student", "grade", "academic_year"),
        pk=pk,
        student__guardian=request.user,
    )
    return render(request, "admissions/application_detail.html", {
        "application": application,
    })
