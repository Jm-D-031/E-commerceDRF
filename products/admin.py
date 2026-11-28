from django.contrib import admin

from .models import Product


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("name", "brand", "category", "gender", "price", "stock", "rating", "is_active")
    list_filter = ("brand", "category", "gender", "is_active")
    search_fields = ("name", "brand", "color")
