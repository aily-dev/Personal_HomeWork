from django.urls import path

from .views import (
    OrderDetailApi,
    OrderCheckoutApi,
    OrderItemDetailApi,
    OrderItemListCreateApi,
    OrderListCreateApi,
)

urlpatterns = [
    path('checkout/', OrderCheckoutApi.as_view(), name='order-checkout'),
    path('', OrderListCreateApi.as_view(), name='order-list-create'),
    path('<int:pk>/', OrderDetailApi.as_view(), name='order-detail'),
    path('items/', OrderItemListCreateApi.as_view(), name='order-item-list-create'),
    path('items/<int:pk>/', OrderItemDetailApi.as_view(), name='order-item-detail'),
]
