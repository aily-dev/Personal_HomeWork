from rest_framework import generics

from .models import Products
from .serializer import Check_Serializer


class Generic_Api(generics.ListCreateAPIView):
    queryset = Products.objects.all()
    serializer_class = Check_Serializer