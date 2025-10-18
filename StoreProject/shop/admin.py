# StoreProject/shop/admin.py

from django.contrib import admin
from .models import Category, Product

# Реєстрація Category
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    # Відображення списку полів в адмін-панелі
    list_display = ['name', 'slug']
    # Автоматичне заповнення 'slug' на основі 'name'
    prepopulated_fields = {'slug': ('name',)}

# Реєстрація Product
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    # Поля, які відображаються у списку
    list_display = ['name', 'slug', 'price', 'available', 'description']
    # Фільтри збоку
    list_filter = ['available', 'name']
    # Поля, які можна редагувати прямо зі списку
    list_editable = ['price', 'available']
    # Автоматичне заповнення 'slug'
    prepopulated_fields = {'slug': ('name',)}