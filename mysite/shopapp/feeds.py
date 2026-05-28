# shopapp/feeds.py
from django.contrib.syndication.views import Feed
from .models import Product

class LatestProductsFeed(Feed):
    title = "Новые товары нашего магазина"
    link = "/shop/products/"
    description = "Обновления списка товаров в реальном времени."

    def items(self):
        # Возвращаем последние 5 товаров
        return Product.objects.all().order_by("-id")[:5]

    def item_title(self, item):
        return item.name

    def item_description(self, item):
        return f"Цена товара: {item.price} руб."
