# careers/urls.py
from django.urls import path
from .views import apply

app_name = "careers"

urlpatterns = [
    path("apply/", apply, name="apply"),
]
