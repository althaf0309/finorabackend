from rest_framework import serializers
from django.utils.text import Truncator

from .models import BlogPost, ContactSubmission


def format_publish_date(value):
    return f"{value.strftime('%B')} {value.day}, {value.year}"


class BlogPostListSerializer(serializers.ModelSerializer):
    published_label = serializers.SerializerMethodField()
    read_time_label = serializers.SerializerMethodField()

    class Meta:
        model = BlogPost
        fields = (
            "slug",
            "title",
            "excerpt",
            "category",
            "cover_image",
            "featured",
            "published_at",
            "published_label",
            "read_time_minutes",
            "read_time_label",
            "author_name",
        )

    def get_published_label(self, obj):
        return format_publish_date(obj.published_at)

    def get_read_time_label(self, obj):
        return f"{obj.read_time_minutes} min read"


class BlogPostDetailSerializer(BlogPostListSerializer):
    meta_title = serializers.SerializerMethodField()
    meta_description = serializers.SerializerMethodField()

    class Meta(BlogPostListSerializer.Meta):
        fields = BlogPostListSerializer.Meta.fields + (
            "content",
            "meta_title",
            "meta_description",
        )

    def get_meta_title(self, obj):
        return obj.meta_title or obj.title

    def get_meta_description(self, obj):
        return obj.meta_description or Truncator(obj.excerpt).chars(160)


class ContactSubmissionSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContactSubmission
        fields = (
            "id",
            "name",
            "email",
            "phone",
            "service",
            "subject",
            "message",
            "created_at",
        )
        read_only_fields = ("id", "created_at")

    def to_internal_value(self, data):
        cleaned = {
            field: value.strip() if isinstance(value, str) else value
            for field, value in data.items()
        }
        return super().to_internal_value(cleaned)

    def validate(self, attrs):
        for field in ("name", "email", "phone", "service", "subject", "message"):
            if not attrs.get(field):
                raise serializers.ValidationError({field: "This field may not be blank."})

        return attrs
