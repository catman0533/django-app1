import csv
from django.shortcuts import render, redirect
from django.http import JsonResponse
from django.views import View
from django.views.generic import DetailView
from django.contrib.auth.mixins import UserPassesTestMixin
from django.contrib.syndication.views import Feed

from rest_framework.viewsets import ModelViewSet
from rest_framework.filters import SearchFilter, OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend

from .models import Product, Order
from .forms import ProductForm, OrderForm
from .serializers import ProductSerializer, OrderSerializer


# --- РАЗДЕЛ ДЛЯ ОБЫЧНЫХ VIEWS (HTML) ---

def shop_index(request):
    return render(request, 'shopapp/index.html')


def products_list(request):
    context = {"products": Product.objects.all()}
    return render(request, 'shopapp/products-list.html', context)


# ДОБАВЛЕНО: Детальная страница товара для работы get_absolute_url
class ProductDetailView(DetailView):
    model = Product
    template_name = "shopapp/product_detail.html"  # убедитесь, что этот шаблон существует, или создайте пустой файл


def orders_list(request):
    context = {"orders": Order.objects.select_related("user").prefetch_related("products").all()}
    return render(request, 'shopapp/orders-list.html', context)


def create_product(request):
    if request.method == "POST":
        form = ProductForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("shopapp:products_list")
    else:
        form = ProductForm()
    return render(request, "shopapp/create-product.html", {"form": form})


def create_order(request):
    if request.method == "POST":
        form = OrderForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("shopapp:orders_list")
    else:
        form = OrderForm()
    return render(request, "shopapp/create-order.html", {"form": form})


# --- МОДУЛЬ 11 (ТЕСТЫ И ЭКСПОРТ) ---

class OrderDetailView(DetailView):
    model = Order
    template_name = "shopapp/order_detail.html"


class OrdersExportView(UserPassesTestMixin, View):
    def test_func(self):
        return self.request.user.is_staff

    def get(self, request):
        orders = Order.objects.order_by("pk").all()
        orders_data = [
            {
                "pk": order.pk,
                "delivery_address": order.delivery_address,
                "promocode": order.promocode,
                "user": order.user.pk,
                "products": [p.pk for p in order.products.all()],
            }
            for order in orders
        ]
        return JsonResponse({"orders": orders_data})


# --- ДОБАВЛЕНО ДЛЯ ПРАКТИЧЕСКОЙ РАБОТЫ (RSS FEED) ---

class LatestProductsFeed(Feed):
    title = "Latest Products Feed"
    link = "/shop/products/"
    description = "Updates on the latest products in our shop."

    def items(self):
        return Product.objects.order_by("-pk")[:10]

    def item_title(self, item):
        return item.name

    def item_description(self, item):
        return item.description or "No description provided."


# --- МОДУЛЬ 14 (REST FRAMEWORK) ---

class ProductViewSet(ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    filter_backends = [SearchFilter, OrderingFilter]
    search_fields = ['name', 'description']
    ordering_fields = ['name', 'price']


class OrderViewSet(ModelViewSet):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer
    filter_backends = [DjangoFilterBackend, OrderingFilter]
    filterset_fields = ['user', 'delivery_address']
    ordering_fields = ['created_at', 'id']

    # модуль 19


from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.models import User
from django.shortcuts import get_object_or_404
from django.views.generic import ListView
from .models import Order  # Замените на вашу модель заказа

class UserOrdersListView(LoginRequiredMixin, ListView):
    """Страница со списком заказов конкретного пользователя."""
    model = Order
    template_name = "shopapp/user_orders.html"
    context_object_name = "orders"

    def get_queryset(self):
        # Получаем ID из URL. Если пользователя нет — вернет 404.
        user_id = self.kwargs.get("user_id")
        self.owner = get_object_or_404(User, pk=user_id)
        # Фильтруем заказы по пользователю и сортируем их
        return Order.objects.filter(user=self.owner).order_by("pk")

    def get_context_data(self, **kwargs):
        # Добавляем объект владельца заказов в контекст шаблона
        context = super().get_context_data(**kwargs)
        context["owner"] = self.owner
        return context

# UserOrdersExportView
from django.core.cache import cache
from django.http import JsonResponse
from django.views import View


class UserOrdersExportView(View):
    """Экспорт заказов пользователя в JSON с низкоуровневым кешированием."""

    def get(self, request, user_id):
        # Проверяем существование пользователя
        owner = get_object_or_404(User, pk=user_id)

        # Формируем уникальный ключ для кеша
        cache_key = f"user_orders_export_{user_id}"

        # Пытаемся получить данные из кеша
        cached_data = cache.get(cache_key)
        if cached_data is not None:
            return JsonResponse(cached_data, safe=False)

        # Если в кеше пусто — берем данные из базы
        orders = Order.objects.filter(user=owner).order_by("pk")

        # Сериализация данных (простой ручной маппинг)
        # Если у вас есть готовый сериализатор, можно использовать его
        serialized_orders = [
            {
                "id": order.id,
                "delivery_address": order.delivery_address,
                "promocode": order.promocode,
                "created_at": order.created_at.strftime("%Y-%m-%d %H:%M:%S") if hasattr(order, 'created_at') else None,
                # Пример для связи ManyToMany с продуктами:
                "products": [product.id for product in order.products.all()] if hasattr(order, 'products') else []
            }
            for order in orders
        ]

        # Сохраняем данные в кеш на 300 секунд (5 минут)
        cache.set(cache_key, serialized_orders, timeout=300)

        return JsonResponse(serialized_orders, safe=False)


