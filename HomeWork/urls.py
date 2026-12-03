
from django.contrib import admin
from django.urls import path , include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('users/', include('users.urls')),
    path('product/' , include('product.urls')),
    path('cart/', include('cart.urls')),
    path('order/', include('order.urls')),
    path('api/', include('home.urls')),

]
