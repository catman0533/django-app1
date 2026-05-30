from django.urls import path
# Добавьте новые функции в этот импорт:
from .views import (
    shop_index,
    products_list,
    orders_list,
    create_product,  # Вот эта функция
    create_order ,    # И
    ProductDetailView,     # Импортируем новый класс деталей товара
    #LatestProductsFeed,     # Импортируем фид
)

from django.urls import path    #  модуль 11
from .feeds import LatestProductsFeed
from .views import OrderDetailView, OrdersExportView
# модуль 14
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ProductViewSet, OrderViewSet # Импортируем созданные ViewSet
from .views import UserOrdersListView, UserOrdersExportView # модуль 19

# Создаем роутер и регистрируем в нем наши ViewSet
router = DefaultRouter()
router.register(r'products', ProductViewSet, basename='product-api')
router.register(r'orders', OrderViewSet, basename='order-api')


app_name = "shopapp"

urlpatterns = [
    path("", shop_index, name="index"),
    path("products/", products_list, name="products_list"),
    # ... ваши существующие маршруты (например, список товаров) ...

    # 1. МАРШРУТ ДЛЯ ДЕТАЛЕЙ ТОВАРА (Необходим для get_absolute_url)
    path('products/<int:pk>/', ProductDetailView.as_view(), name='product_details'),

    # 2. МАРШРУТ ДЛЯ RSS-ЛЕНТЫ
    path('products/latest/feed/', LatestProductsFeed(), name='products_feed'),
    path("orders/", orders_list, name="orders_list"),
    # Теперь эти строки не будут красными:
    path("products/create/", create_product, name="create_product"),
    path("orders/create/", create_order, name="create_order"),
    #  модуль 11
    path("orders/<int:pk>/", OrderDetailView.as_view(), name="order_details"),
    path("orders/export/", OrdersExportView.as_view(), name="orders-export"),
    # модуль 14
    path('api/', include(router.urls)),
    # модуль 19
    path("users/<int:user_id>/orders/", UserOrdersListView.as_view(), name="user_orders"),
    path("users/<int:user_id>/orders/export/", UserOrdersExportView.as_view(), name="user_orders_export"),

]
