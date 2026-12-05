from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render
from .forms import ParentSignUpForm


def signup(request):
    if request.user.is_authenticated:
        return redirect("accounts:dashboard")

    form = ParentSignUpForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = form.save()
        login(request, user)
        messages.success(request, "Your parent account has been created.")
        return redirect("accounts:dashboard")

    return render(request, "accounts/signup.html", {"form": form})


@login_required
def dashboard(request):
    if request.user.is_staff:
        return redirect("admin:index")

    students = (
        request.user.students
        .prefetch_related("applications__grade", "applications__academic_year")
        .order_by("-created_at")
    )
    return render(request, "accounts/dashboard.html", {"students": students})
