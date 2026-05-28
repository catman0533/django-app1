from django.db import models
from django.contrib.auth.models import User
from django.db import models
from django.utils.translation import gettext_lazy as _
from django.urls import reverse

class Product(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.PositiveSmallIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    is_archived = models.BooleanField(default=False)
    # Добавляем поле скидки (по умолчанию 0)
    discount = models.PositiveSmallIntegerField(default=0)

    # модуль 18

    def get_absolute_url(self):
        # Укажите имя вашего URL-маршрута для детальной страницы товара
        return reverse("shopapp:product_details", kwargs={"pk": self.pk})
    # Модуль 13
    class Meta:
        verbose_name = _("product")
        verbose_name_plural = _("products")

    def __str__(self):
        return self.name


class Order(models.Model):
    delivery_address = models.TextField(null=True, blank=True)
    promocode = models.CharField(max_length=20, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    products = models.ManyToManyField(Product, related_name='orders')

    # модуль 13
    class Meta:
        verbose_name = _("order")
        verbose_name_plural = _("orders")

    def __str__(self):
        return f"Order #{self.pk} by {self.user.username}"

# модуль 11
# запишу команду по созданию фиксутры сюда
# python manage.py dumpdata auth.user shopapp.product
# shopapp.order --indent 2 > shopapp/fixtures/orders-fixture.json



