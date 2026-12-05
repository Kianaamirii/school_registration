from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required

from .forms import ParentSignUpForm


def signup(request):

    if request.user.is_authenticated:
        return redirect("accounts:dashboard")

    if request.method == "POST":
        form = ParentSignUpForm(request.POST)

        if form.is_valid():
            user = form.save()

            login(request, user)

            return redirect("accounts:dashboard")

    else:
        form = ParentSignUpForm()

    return render(
        request,
        "accounts/signup.html",
        {"form": form}
    )


@login_required
def dashboard(request):

    students = request.user.students.prefetch_related(
        "applications"
    ).order_by("-created_at")

    return render(
        request,
        "accounts/dashboard.html",
        {"students": students}
    )
