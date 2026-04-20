from django.urls import path
# Добавьте новые функции в этот импорт:
from .views import (
    shop_index,
    products_list,
    orders_list,
    create_product,  # Вот эта функция
    create_order     # И эта
)

app_name = "shopapp"

urlpatterns = [
    path("", shop_index, name="index"),
    path("products/", products_list, name="products_list"),
    path("orders/", orders_list, name="orders_list"),
    # Теперь эти строки не будут красными:
    path("products/create/", create_product, name="create_product"),
    path("orders/create/", create_order, name="create_order"),
]
