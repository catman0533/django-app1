from django.core.management import BaseCommand
from shopapp.models import Product

class Command(BaseCommand):
    def handle(self, *args, **options):
        products = ["Smartphone", "Laptop", "Desktop"]
        for p_name in products:
            product, created = Product.objects.get_or_create(name=p_name, price=1000)
            self.stdout.write(f"Created product {product.name}")
