# StoreProject/shop/views.py
from django.shortcuts import render
from .models import Product # Імпортуємо модель, щоб отримати товари

def product_list(request):
    # Отримуємо з бази даних тільки ті товари, які позначені як доступні
    products = Product.objects.filter(available=True)
    
    # Рендеримо (відтворюємо) шаблон, передаючи йому список товарів
    return render(request, 'shop/product/list.html', {'products': products})