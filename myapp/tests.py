from django.test import TestCase
from django.urls import reverse

from .models import Item


class ItemViewsTests(TestCase):
    def setUp(self):
        self.item = Item.objects.create(
            name="Test item",
            description="Test description",
            price="12.50",
        )

    def test_index_displays_items(self):
        response = self.client.get(reverse("index"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Test item")

    def test_detail_displays_item(self):
        response = self.client.get(reverse("detail", args=[self.item.id]))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Test item")

    def test_missing_detail_returns_404(self):
        response = self.client.get(reverse("detail", args=[999999]))

        self.assertEqual(response.status_code, 404)

    def test_item_page_displays_items(self):
        response = self.client.get(reverse("item"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Test item")
