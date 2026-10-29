from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

from .views import Current_User_Api, Register_Api

urlpatterns = [
    path('register/', Register_Api.as_view(), name='users-register'),
    path('login/', TokenObtainPairView.as_view(), name='users-login'),
    path('refresh/', TokenRefreshView.as_view(), name='users-refresh'),
    path('me/', Current_User_Api.as_view(), name='users-current'),
]
