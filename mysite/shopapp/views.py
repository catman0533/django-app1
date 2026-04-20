from django.shortcuts import render
from .models import Product, Order
from django.shortcuts import render, redirect
from .forms import ProductForm, OrderForm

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
