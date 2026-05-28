# shopapp/sitemaps.py
from django.contrib.sitemaps import Sitemap
from .models import Product

class ShopSitemap(Sitemap):
    changefreq = "weekly"
    priority = 0.9

    def items(self):
        # Возвращает объекты, у которых есть метод get_absolute_url
        return Product.objects.all().order_by("-id")
