from django.core.management import call_command
from rest_framework import status
from rest_framework.test import APITestCase

from .models import Product


class ProductAPITests(APITestCase):
    def setUp(self):
        call_command("seed_products", verbosity=0)

    def test_seed_has_at_least_20_rows(self):
        self.assertGreaterEqual(Product.objects.count(), 20)

    def test_list_is_paginated(self):
        r = self.client.get("/api/products/")
        self.assertEqual(r.status_code, status.HTTP_200_OK)
        self.assertIn("results", r.data)
        self.assertLessEqual(len(r.data["results"]), 10)

    def test_detail(self):
        pk = Product.objects.first().pk
        r = self.client.get(f"/api/products/{pk}/")
        self.assertEqual(r.status_code, status.HTTP_200_OK)
        self.assertIn("in_stock", r.data)

    def test_filter_by_brand(self):
        r = self.client.get("/api/products/?brand=nike")
        self.assertEqual(r.status_code, status.HTTP_200_OK)
        self.assertTrue(all(i["brand"] == "Nike" for i in r.data["results"]))

    def test_price_range(self):
        r = self.client.get("/api/products/?min_price=50&max_price=100")
        for item in r.data["results"]:
            self.assertTrue(50 <= float(item["price"]) <= 100)

    def test_create_validates_price(self):
        r = self.client.post(
            "/api/products/",
            {"name": "Bad", "brand": "X", "category": "casual", "color": "red",
             "sizes": "8", "price": "-5"},
            format="json",
        )
        self.assertEqual(r.status_code, status.HTTP_400_BAD_REQUEST)
