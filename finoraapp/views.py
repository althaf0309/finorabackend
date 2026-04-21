from xml.etree.ElementTree import Element, SubElement, tostring

from django.conf import settings
from django.http import HttpResponse
from rest_framework import generics, permissions, status
from rest_framework.response import Response
from rest_framework.throttling import ScopedRateThrottle
from rest_framework.views import APIView

from .models import BlogPost, ContactSubmission
from .serializers import (
    BlogPostDetailSerializer,
    BlogPostListSerializer,
    ContactSubmissionSerializer,
)


class PublicAPIViewMixin:
    authentication_classes = []
    permission_classes = [permissions.AllowAny]


STATIC_SITEMAP_PATHS = [
    "/",
    "/about",
    "/services",
    "/services/bookkeeping-services",
    "/services/backlog-accounts",
    "/services/audit-assistance",
    "/services/vat-corporate-tax-registration-filing",
    "/blog",
    "/contact",
    "/testimonials",
    "/privacy-policy",
    "/terms-and-conditions",
]


def sitemap_xml_view(request):
    urlset = Element("urlset", xmlns="http://www.sitemaps.org/schemas/sitemap/0.9")

    for path in STATIC_SITEMAP_PATHS:
        url = SubElement(urlset, "url")
        SubElement(url, "loc").text = f"{settings.SITE_URL}{path}"

    for post in BlogPost.objects.filter(is_published=True):
        url = SubElement(urlset, "url")
        SubElement(url, "loc").text = f"{settings.SITE_URL}{post.get_absolute_url()}"
        SubElement(url, "lastmod").text = post.updated_at.date().isoformat()

    xml_content = tostring(urlset, encoding="utf-8", xml_declaration=True)
    return HttpResponse(xml_content, content_type="application/xml")


class HealthCheckAPIView(PublicAPIViewMixin, APIView):
    def get(self, request, *args, **kwargs):
        return Response({"status": "ok"})


class BlogPostListAPIView(PublicAPIViewMixin, generics.ListAPIView):
    serializer_class = BlogPostListSerializer

    def get_queryset(self):
        return BlogPost.objects.filter(is_published=True)


class BlogPostDetailAPIView(PublicAPIViewMixin, generics.RetrieveAPIView):
    serializer_class = BlogPostDetailSerializer
    lookup_field = "slug"

    def get_queryset(self):
        return BlogPost.objects.filter(is_published=True)


class ContactSubmissionCreateAPIView(PublicAPIViewMixin, generics.CreateAPIView):
    queryset = ContactSubmission.objects.all()
    serializer_class = ContactSubmissionSerializer
    throttle_classes = [ScopedRateThrottle]
    throttle_scope = "contact_submissions"

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        headers = self.get_success_headers(serializer.data)

        return Response(
            {
                "message": "Thank you! Your message has been saved successfully.",
                "submission": serializer.data,
            },
            status=status.HTTP_201_CREATED,
            headers=headers,
        )
