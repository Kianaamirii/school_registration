from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("accounts/", include("accounts.urls")),
    path("admissions/", include("admissions.urls")),
    path("", include("pages.urls")),
]
