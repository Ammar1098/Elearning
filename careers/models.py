# careers/models.py
from django.db import models
from django.core.exceptions import ValidationError
from django.core.validators import FileExtensionValidator

def validate_file_size_1mb(file_obj):
    if file_obj.size > 1024 * 1024:  # 1 MB
        raise ValidationError("Max file size is 1 MB.")

class Application(models.Model):
    ROLE_CHOICES = [
        ("Job", "Job"),
        ("Internship", "Internship"),
    ]

    created_at = models.DateTimeField(auto_now_add=True)
    position = models.CharField(max_length=120, help_text="Job title auto-captured from the card.")
    role = models.CharField(max_length=20, choices=ROLE_CHOICES)
    name = models.CharField(max_length=120)
    email = models.EmailField()
    phone = models.CharField(max_length=30)
    experience = models.TextField()
    cv = models.FileField(
        upload_to="cvs/",
        validators=[FileExtensionValidator(["pdf"]), validate_file_size_1mb],
        help_text="PDF only, max 1 MB.",
    )

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.name} — {self.position} ({self.role})"
