from django.urls import path
from .views import (
    CategoryListAPIView,
    CategoryProductsAPIView,
    ProductSearchAPIView
)

urlpatterns = [
    path('categories/', CategoryListAPIView.as_view()),
    path('categories/<int:category_id>/products/', CategoryProductsAPIView.as_view()),
    path('products/search/', ProductSearchAPIView.as_view()),
]