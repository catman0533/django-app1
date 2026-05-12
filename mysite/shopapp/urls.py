from django.urls import path
# Добавьте новые функции в этот импорт:
from .views import (
    shop_index,
    products_list,
    orders_list,
    create_product,  # Вот эта функция
    create_order     # И эта
)
from django.urls import path    #  модуль 11
from .views import OrderDetailView, OrdersExportView

app_name = "shopapp"

urlpatterns = [
    path("", shop_index, name="index"),
    path("products/", products_list, name="products_list"),
    path("orders/", orders_list, name="orders_list"),
    # Теперь эти строки не будут красными:
    path("products/create/", create_product, name="create_product"),
    path("orders/create/", create_order, name="create_order"),
    #  модуль 11
    path("orders/<int:pk>/", OrderDetailView.as_view(), name="order_details"),
    path("orders/export/", OrdersExportView.as_view(), name="orders-export"),

]
