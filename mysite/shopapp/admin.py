import csv
from django.contrib import admin
from django.db.models import QuerySet
from django.http import HttpRequest
from django.urls import path
from django.shortcuts import render, redirect
from django.contrib import messages

from .models import Product, Order
from .forms import CSVImportForm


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
    list_display = "pk", "name", "price", "discount", "is_archived"
    list_display_links = "pk", "name"
    actions = [mark_archived]
    search_fields = "name", "price"

    # 4. Группировка полей (Fieldsets)
    fieldsets = [
        (None, {
            "fields": ("name", "description"),
        }),
        ("Цены и скидки", {
            "fields": ("price", "discount"),
            "description": "Здесь настраивается стоимость товара и акции",
        }),
        ("Дополнительные опции", {
            "fields": ("stock", "is_archived"),
            "classes": ("collapse",),
        }),
    ]

    inlines = [OrderInline]


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = "pk", "delivery_address", "promocode", "created_at", "user"
    search_fields = "delivery_address", "user__username"

    # --- КОД ДЛЯ ПРАКТИЧЕСКОЙ РАБОТЫ ---

    # Подключаем кастомный шаблон со ссылкой на импорт
    change_list_template = "shopapp/orders_changelist.html"

    def get_urls(self):
        urls = super().get_urls()
        custom_urls = [
            path('import-csv/', self.admin_site.admin_view(self.import_csv), name='import_csv'),
        ]
        return custom_urls + urls

    def import_csv(self, request: HttpRequest):
        if request.method == "POST":
            form = CSVImportForm(request.POST, request.FILES)
            if form.is_valid():
                csv_file = request.FILES["csv_file"]
                # Читаем файл
                file_data = csv_file.read().decode("utf-8").splitlines()
                reader = csv.DictReader(file_data)

                created_count = 0
                for row in reader:
                    try:
                        # Создаем заказ. Названия полей берем из вашей модели Order (user, delivery_address, promocode)
                        order = Order.objects.create(
                            user_id=row.get("user_id"),
                            delivery_address=row.get("delivery_address"),
                            promocode=row.get("promocode", "")
                        )

                        # Привязываем товары (передаются через запятую, например: 1,2,3)
                        product_ids = row.get("product_ids", "").split(",")
                        for p_id in product_ids:
                            if p_id.strip():
                                product = Product.objects.get(id=int(p_id.strip()))
                                order.products.add(product)

                        order.save()
                        created_count += 1
                    except Exception as e:
                        self.message_user(request, f"Ошибка при обработке строки: {e}", level=messages.ERROR)
                        return redirect("admin:shopapp_order_changelist")

                self.message_user(request, f"Успешно импортировано заказов: {created_count}", level=messages.SUCCESS)
                return redirect("admin:shopapp_order_changelist")
        else:
            form = CSVImportForm()

        context = {
            "form": form,
            "title": "Импорт заказов из CSV"
        }
        return render(request, "admin/csv_form.html", context)
