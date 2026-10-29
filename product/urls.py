from django.urls import path

from product.views import Generic_Api

urlpatterns = [
    path('', Generic_Api.as_view()),
    path('products/', Generic_Api.as_view()),
]