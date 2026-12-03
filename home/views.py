
from rest_framework.views import APIView
from rest_framework.response import Response
from django.shortcuts import get_object_or_404

from product.models import Category

from .serializers import CategorySerializer, ProductSerializer
from .services import (
    get_all_categories,
    get_products_by_category,
    search_products
)


class CategoryListAPIView(APIView):

    def get(self, request):
        categories = get_all_categories()

        serializer = CategorySerializer(categories, many=True)

        return Response(serializer.data)


class CategoryProductsAPIView(APIView):

    def get(self, request, category_id):

        get_object_or_404(Category, id=category_id)

        products = get_products_by_category(category_id)

        serializer = ProductSerializer(products, many=True)

        return Response(serializer.data)


class ProductSearchAPIView(APIView):

    def get(self, request):
        query = request.query_params.get('q', '').strip()

        if not query:
            return Response(
                {'error': 'Search query is required'},
                status=400
            )

        products = search_products(query)

        serializer = ProductSerializer(products, many=True)

        return Response(serializer.data)
