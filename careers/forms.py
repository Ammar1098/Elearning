# careers/forms.py
from django import forms
from .models import Application

class ApplicationForm(forms.ModelForm):
    class Meta:
        model = Application
        fields = ["position", "role", "name", "email", "phone", "experience", "cv"]

    # (Model already validates extension + size; you can add extra checks here if you want.)
