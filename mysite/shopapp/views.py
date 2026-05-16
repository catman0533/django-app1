from django.shortcuts import render
from .models import Product, Order
from django.shortcuts import render, redirect
from .forms import ProductForm, OrderForm

# модуль 11
from django.http import JsonResponse
from django.views import View
from django.views.generic import DetailView
from django.contrib.auth.mixins import UserPassesTestMixin
from .models import Order

def shop_index(request):
    return render(request, 'shopapp/index.html')

def products_list(request):
    context = {"products": Product.objects.all()}
    return render(request, 'shopapp/products-list.html', context)

def orders_list(request):
    # Используем prefetch_related для оптимизации запросов к ManyToMany
    context = {"orders": Order.objects.select_related("user").prefetch_related("products").all()}
    return render(request, 'shopapp/orders-list.html', context)

def create_product(request):
    if request.method == "POST":
        form = ProductForm(request.POST)
        if form.is_valid():
            form.save() # Сохраняем в БД
            return redirect("shopapp:products_list") # Уходим на список товаров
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


# модуль 11

# Это View для первого теста (ему нужен шаблон)
class OrderDetailView(DetailView):
    model = Order
    template_name = "shopapp/order_detail.html"

# Это View для второго теста (ему шаблон НЕ НУЖЕН)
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

# модуль 14
from rest_framework.viewsets import ModelViewSet
from rest_framework.filters import SearchFilter, OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend

from .models import Product, Order
from .serializers import ProductSerializer, OrderSerializer


class ProductViewSet(ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer

    # Добавляем фильтры: Поиск и Сортировка по заданию
    filter_backends = [SearchFilter, OrderingFilter]
    search_fields = ['name', 'description']  # Поля для текстового поиска (?search=...)
    ordering_fields = ['name', 'price']  # Поля, по которым можно сортировать (?ordering=...)


class OrderViewSet(ModelViewSet):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer

    # Добавляем фильтры: Точная фильтрация DjangoFilter и Сортировка
    filter_backends = [DjangoFilterBackend, OrderingFilter]
    filterset_fields = ['user', 'delivery_address']  # Поля для точного совпадения (?user=1)
    ordering_fields = ['created_at', 'id']  # Поля для сортировки
