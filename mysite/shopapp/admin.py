from django.contrib import admin
from django.db.models import QuerySet
from django.http import HttpRequest
from .models import Product, Order


# 1. Отображение заказов прямо внутри страницы товара (ManyToMany наоборот)
class OrderInline(admin.TabularInline):
    model = Order.products.through


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    # 2. Групповое действие (Action)
    @admin.action(description="Архивировать выбранные товары")
    def mark_archived(self, request: HttpRequest, queryset: QuerySet):
        queryset.update(is_archived=True)

    # 3. Настройка списка
    list_display = "pk", "name", "price", "discount", "is_archived"  # Добавили discount в таблицу
    list_display_links = "pk", "name"
    actions = [mark_archived]
    search_fields = "name", "price"  # Поиск по строке и числу

    # 4. Группировка полей (Fieldsets)
    fieldsets = [
        (None, {
            "fields": ("name", "description"),
        }),
        ("Цены и скидки", {
            "fields": ("price", "discount"),  # Теперь discount здесь
            "description": "Здесь настраивается стоимость товара и акции",
        }),
        ("Дополнительные опции", {
            "fields": ("stock", "is_archived"),
            "classes": ("collapse",),  # Сворачиваемая группа
        }),
    ]

    inlines = [OrderInline]


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = "pk", "delivery_address", "promocode", "created_at", "user"
    search_fields = "delivery_address", "user__username"
