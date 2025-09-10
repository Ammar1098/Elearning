# careers/admin.py
from django.contrib import admin
from django.utils.html import format_html
from .models import Application

@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
    list_display = ("created_at", "name", "position", "role", "email", "phone", "cv_link")
    list_filter = ("role", "position", "created_at")
    search_fields = ("name", "email", "phone", "position", "experience")
    readonly_fields = ("created_at",)

    def cv_link(self, obj):
        if obj.cv:
            return format_html('<a href="{}" target="_blank">Download CV</a>', obj.cv.url)
        return "—"
    cv_link.short_description = "CV"
