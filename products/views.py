from django.db.models import Count
from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from .models import Product
from .serializers import ProductSerializer


class ProductViewSet(viewsets.ModelViewSet):
    """
    list:      GET    /api/products/
    retrieve:  GET    /api/products/<id>/
    create:    POST   /api/products/
    update:    PUT    /api/products/<id>/
    partial:   PATCH  /api/products/<id>/
    destroy:   DELETE /api/products/<id>/

    Query params for the list:
      ?brand=Nike  ?category=running  ?gender=women  ?color=black
      ?min_price=50  ?max_price=150  ?in_stock=true
      ?search=air    ?ordering=price  /  ?ordering=-rating
    """

    serializer_class = ProductSerializer
    search_fields = ["name", "brand", "color", "description"]
    ordering_fields = ["price", "rating", "created_at", "name"]

    def get_queryset(self):
        qs = Product.objects.filter(is_active=True)
        p = self.request.query_params

        if brand := p.get("brand"):
            qs = qs.filter(brand__iexact=brand)
        if category := p.get("category"):
            qs = qs.filter(category__iexact=category)
        if gender := p.get("gender"):
            qs = qs.filter(gender__iexact=gender)
        if color := p.get("color"):
            qs = qs.filter(color__icontains=color)
        if min_price := p.get("min_price"):
            qs = qs.filter(price__gte=min_price)
        if max_price := p.get("max_price"):
            qs = qs.filter(price__lte=max_price)
        if p.get("in_stock", "").lower() in {"true", "1", "yes"}:
            qs = qs.filter(stock__gt=0)
        return qs

    @action(detail=False, methods=["get"])
    def brands(self, request):
        """GET /api/products/brands/ - brands with product counts."""
        data = (
            Product.objects.filter(is_active=True)
            .values("brand")
            .annotate(products=Count("id"))
            .order_by("brand")
        )
        return Response(list(data))

    @action(detail=False, methods=["get"])
    def top_rated(self, request):
        """GET /api/products/top_rated/ - the 5 best-rated shoes."""
        qs = self.get_queryset().order_by("-rating", "id")[:5]
        return Response(self.get_serializer(qs, many=True).data)
