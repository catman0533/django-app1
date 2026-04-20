from django.core.management import BaseCommand
from django.contrib.auth.models import User
from shopapp.models import Order, Product

class Command(BaseCommand):
    def handle(self, *args, **options):
        user = User.objects.get(username="admin") # Убедитесь, что суперюзер создан
        order, created = Order.objects.get_or_create(delivery_address="Ulitsa Pushkina", user=user)
        products = Product.objects.all()
        order.products.set(products)
        self.stdout.write(f"Created order {order.id}")
