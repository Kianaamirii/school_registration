from django.urls import path
from . import views

app_name = "admissions"
urlpatterns = [
    path("register/", views.student_registration, name="register"),
    path("applications/<int:pk>/", views.application_detail, name="detail"),
]
