from django.contrib import admin
from .models import Product, Order

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = "pk", "name", "price", "archived"
    list_display_links = "pk", "name"

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = "pk", "user", "created_at"

