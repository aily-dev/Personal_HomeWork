from django.db import transaction
from rest_framework import generics, serializers, status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from cart.models import Cart, CartItem
from product.models import Products
from .models import Order, OrderItem
from .serializer import OrderItemSerializer, OrderSerializer


class OrderCheckoutSerializer(serializers.Serializer):
    product = serializers.PrimaryKeyRelatedField(queryset=Products.objects.all())
    quantity = serializers.IntegerField(min_value=1, default=1)


class OrderCheckoutApi(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = OrderCheckoutSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        product = serializer.validated_data['product']
        quantity = serializer.validated_data['quantity']

        with transaction.atomic():
            cart = Cart.objects.filter(
                user=request.user,
                is_active=True,
            ).order_by('-created_at').first()
            if cart is None:
                cart = Cart.objects.create(user=request.user)

            cart_item, created = CartItem.objects.get_or_create(
                cart=cart,
                product=product,
                defaults={'quantity': quantity},
            )
            if not created:
                cart_item.quantity += quantity
                cart_item.save(update_fields=['quantity', 'updated_at'])

            order = Order.objects.create(user=request.user)
            OrderItem.objects.create(
                order=order,
                product=cart_item.product,
                quantity=quantity,
            )

        return Response(
            {
                'message': 'Order created successfully.',
                'order': OrderSerializer(order).data,
            },
            status=status.HTTP_201_CREATED,
        )


class OrderListCreateApi(generics.ListCreateAPIView):
    serializer_class = OrderSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Order.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class OrderDetailApi(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = OrderSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Order.objects.filter(user=self.request.user)


class OrderItemListCreateApi(generics.ListCreateAPIView):
    serializer_class = OrderItemSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return OrderItem.objects.filter(order__user=self.request.user)


class OrderItemDetailApi(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = OrderItemSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return OrderItem.objects.filter(order__user=self.request.user)
