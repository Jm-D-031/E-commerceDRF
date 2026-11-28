from rest_framework import serializers

from .models import Product


class ProductSerializer(serializers.ModelSerializer):
    in_stock = serializers.SerializerMethodField()
    size_list = serializers.SerializerMethodField()

    class Meta:
        model = Product
        fields = [
            "id",
            "name",
            "brand",
            "category",
            "gender",
            "color",
            "sizes",
            "size_list",
            "description",
            "price",
            "stock",
            "in_stock",
            "rating",
            "image_url",
            "is_active",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["created_at", "updated_at"]

    def get_in_stock(self, obj):
        return obj.stock > 0

    def get_size_list(self, obj):
        return [s.strip() for s in obj.sizes.split(",") if s.strip()]

    def validate_price(self, value):
        if value <= 0:
            raise serializers.ValidationError("Price must be greater than zero.")
        return value

    def validate_rating(self, value):
        if not 0 <= value <= 5:
            raise serializers.ValidationError("Rating must be between 0 and 5.")
        return value
