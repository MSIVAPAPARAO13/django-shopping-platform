from django.test import TestCase
from django.urls import reverse
from django.contrib.auth.models import User

from .models import Item


class ItemViewsTests(TestCase):
    def setUp(self):
        self.item = Item.objects.create(
            name="Test item",
            description="Test description",
            price="12.50",
        )

    def test_index_displays_items(self):
        response = self.client.get(reverse("myapp:index"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Test item")

    def test_detail_displays_item(self):
        response = self.client.get(reverse("myapp:detail", args=[self.item.id]))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Test item")

    def test_missing_detail_returns_404(self):
        response = self.client.get(reverse("myapp:detail", args=[999999]))

        self.assertEqual(response.status_code, 404)

    def test_create_requires_login(self):
        response = self.client.get(reverse("myapp:create_item"))

        self.assertRedirects(
            response,
            f'{reverse("login")}?next={reverse("myapp:create_item")}',
        )

    def test_update_requires_login(self):
        response = self.client.get(
            reverse("myapp:update_item", args=[self.item.id])
        )

        self.assertRedirects(
            response,
            f'{reverse("login")}?next={reverse("myapp:update_item", args=[self.item.id])}',
        )

    def test_delete_requires_login(self):
        response = self.client.post(
            reverse("myapp:delete_item", args=[self.item.id])
        )

        self.assertRedirects(
            response,
            f'{reverse("login")}?next={reverse("myapp:delete_item", args=[self.item.id])}',
        )
        self.assertTrue(Item.objects.filter(pk=self.item.pk).exists())

    def test_authenticated_user_can_open_create_form(self):
        user = User.objects.create_user(
            username="alice",
            password="StrongPass123!",
        )
        self.client.force_login(user)

        response = self.client.get(reverse("myapp:create_item"))

        self.assertEqual(response.status_code, 200)
