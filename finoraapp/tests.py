from datetime import date

from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from .models import BlogPost, ContactSubmission


class FinoraApiTests(APITestCase):
    def setUp(self):
        self.post = BlogPost.objects.create(
            title="Test Blog Post",
            slug="test-blog-post",
            excerpt="A short excerpt.",
            category="Tax",
            cover_image="blog-tax",
            content="<p>Paragraph one.</p><p>Paragraph two.</p>",
            author_name="Finora Editorial",
            meta_title="Custom Meta Title",
            meta_description="Custom meta description.",
            read_time_minutes=6,
            published_at=date(2026, 12, 31),
            featured=True,
        )

    def test_blog_list_returns_seeded_shape(self):
        response = self.client.get(reverse("blog-list"))

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data[0]["slug"], self.post.slug)
        self.assertEqual(response.data[0]["read_time_label"], "6 min read")

    def test_blog_detail_returns_content(self):
        response = self.client.get(reverse("blog-detail", kwargs={"slug": self.post.slug}))

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["content"], self.post.content)
        self.assertEqual(response.data["meta_title"], self.post.meta_title)
        self.assertEqual(response.data["meta_description"], self.post.meta_description)
        self.assertEqual(response.data["author_name"], self.post.author_name)

    def test_health_check_returns_ok(self):
        response = self.client.get(reverse("health-check"))

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["status"], "ok")

    def test_sitemap_contains_blog_slug(self):
        response = self.client.get(reverse("sitemap-xml"))

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn("/blog/test-blog-post", response.content.decode())
        self.assertIn("/privacy-policy", response.content.decode())
        self.assertIn("/terms-and-conditions", response.content.decode())

    def test_contact_submission_is_saved(self):
        payload = {
            "name": "Amina Noor",
            "email": "amina@example.com",
            "phone": "+971501234567",
            "service": "VAT Registration & Corporate Tax Registration and Filing",
            "subject": "Need VAT filing help",
            "message": "Please contact me about our quarterly filing.",
        }

        response = self.client.post(reverse("contact-create"), payload, format="json")

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(ContactSubmission.objects.count(), 1)
        self.assertEqual(response.data["submission"]["name"], payload["name"])

# Create your tests here.
