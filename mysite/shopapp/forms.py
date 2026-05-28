from django import forms
from .models import Product, Order

class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        # Указываем поля, которые пользователь будет заполнять
        fields = "name", "price", "description", "discount", "stock"

class OrderForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = "delivery_address", "promocode", "user", "products"
# моуль 18
class CSVImportForm(forms.Form):
    csv_file = forms.FileField(label="Выберите файл в формате CSV")
