from django.urls import path

from .views import (
    CartDetailApi,
    CartItemDetailApi,
    CartItemListCreateApi,
    CartListCreateApi,
)

urlpatterns = [
    path('', CartListCreateApi.as_view(), name='cart-list-create'),
    path('<int:pk>/', CartDetailApi.as_view(), name='cart-detail'),
    path('items/', CartItemListCreateApi.as_view(), name='cart-item-list-create'),
    path('items/<int:pk>/', CartItemDetailApi.as_view(), name='cart-item-detail'),
]
