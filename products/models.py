from django.db import models


class Product(models.Model):
    class Category(models.TextChoices):
        RUNNING = "running", "Running"
        SNEAKERS = "sneakers", "Sneakers"
        CASUAL = "casual", "Casual"
        FORMAL = "formal", "Formal"
        BOOTS = "boots", "Boots"
        SANDALS = "sandals", "Sandals"

    class Gender(models.TextChoices):
        MEN = "men", "Men"
        WOMEN = "women", "Women"
        UNISEX = "unisex", "Unisex"

    name = models.CharField(max_length=150)
    brand = models.CharField(max_length=80, db_index=True)
    category = models.CharField(max_length=20, choices=Category.choices, db_index=True)
    gender = models.CharField(max_length=10, choices=Gender.choices, default=Gender.UNISEX)
    color = models.CharField(max_length=40)
    sizes = models.CharField(
        max_length=120,
        help_text="Comma-separated available sizes, e.g. 7,8,9,10",
    )
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=8, decimal_places=2)
    stock = models.PositiveIntegerField(default=0)
    rating = models.DecimalField(max_digits=2, decimal_places=1, default=0)
    image_url = models.URLField(blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at", "id"]

    def __str__(self):
        return f"{self.brand} {self.name}"
