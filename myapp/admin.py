from django.contrib import admin
from django_summernote.admin import SummernoteModelAdmin
from .models import Contact, Blog, Category, Tag



@admin.register(Blog)
class BlogAdmin(SummernoteModelAdmin):
    # Enable WYSIWYG editor for the 'content' field
    summernote_fields = ('content',)

    # Optional (nice to have)
    list_display = ('title', 'author', 'category', 'read_time', 'created_at')
    list_filter = ('category', 'tags', 'created_at')
    search_fields = ('title', 'author', 'description', 'content')
    date_hierarchy = 'created_at'


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    search_fields = ('name',)


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    search_fields = ('name',)


@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ("first_name", "last_name", "email", "phone", "created_at")
    search_fields = ("first_name", "last_name", "email", "phone")

