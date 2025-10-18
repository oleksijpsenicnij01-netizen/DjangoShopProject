# StoreProject/shop/urls.py
from django.urls import path
from . import views

app_name = 'shop'

urlpatterns = [
    # Встановлюємо функцію product_list як обробник головної сторінки
    path('', views.product_list, name='product_list'),
]