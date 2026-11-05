from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from .serializer import RegisterSerializer


class Register_Api(generics.CreateAPIView):
    serializer_class = RegisterSerializer



class Current_User_Api(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        user = request.user
        return Response({
            'id': user.pk,
            'username': user.get_username(),
            'email': user.email,
        })
