# StoreProject/StoreProject/urls.py
from django.contrib import admin
from django.urls import path, include 

urlpatterns = [
    path('admin/', admin.site.urls),
    # Підключаємо URL-адреси додатку shop до кореневого шляху
    path('', include('shop.urls', namespace='shop')), 
]