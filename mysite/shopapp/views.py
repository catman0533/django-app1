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
