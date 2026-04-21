from django import forms
from django.contrib import admin
from django_ckeditor_5.widgets import CKEditor5Widget

from .models import BlogPost, ContactSubmission


class BlogPostAdminForm(forms.ModelForm):
    class Meta:
        model = BlogPost
        fields = "__all__"
        widgets = {
            "content": CKEditor5Widget(config_name="blog"),
        }


@admin.register(BlogPost)
class BlogPostAdmin(admin.ModelAdmin):
    form = BlogPostAdminForm
    list_display = ("title", "author_name", "category", "published_at", "featured", "is_published")
    list_filter = ("category", "featured", "is_published", "published_at")
    prepopulated_fields = {"slug": ("title",)}
    search_fields = ("title", "excerpt", "author_name", "meta_title", "meta_description")
    readonly_fields = ("created_at", "updated_at")
    fieldsets = (
        (
            "Article Details",
            {
                "fields": (
                    "title",
                    "slug",
                    "excerpt",
                    "category",
                    "cover_image",
                )
            },
        ),
        (
            "Content",
            {
                "fields": ("content",),
                "classes": ("wide",),
            },
        ),
        (
            "SEO",
            {
                "fields": ("author_name", "meta_title", "meta_description"),
                "description": "Set article author and search metadata. Blank SEO fields fall back to the article title and excerpt.",
            },
        ),
        (
            "Publishing",
            {
                "fields": (
                    "published_at",
                    "read_time_minutes",
                    "featured",
                    "is_published",
                    "created_at",
                    "updated_at",
                )
            },
        ),
    )


@admin.register(ContactSubmission)
class ContactSubmissionAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "service", "subject", "created_at")
    list_filter = ("service", "created_at")
    search_fields = ("name", "email", "phone", "subject", "message")
