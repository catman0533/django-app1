from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from .models import Product, Order


# --- PRODUCT VIEWS ---

class ProductListView(ListView):
    queryset = Product.objects.filter(archived=False)


class ProductDetailView(DetailView):
    model = Product


class ProductCreateView(CreateView):
    model = Product
    fields = "name", "price", "description"
    success_url = reverse_lazy("store:product_list")


class ProductUpdateView(UpdateView):
    model = Product
    fields = "name", "price", "description"
    template_name_suffix = "_form"

    def get_success_url(self):
        return reverse_lazy("store:product_detail", kwargs={"pk": self.object.pk})


class ProductArchiveView(UpdateView):
    model = Product
    fields = []
    template_name_suffix = "_confirm_archive"
    success_url = reverse_lazy("store:product_list")

    def form_valid(self, form):
        form.instance.archived = True
        return super().form_valid(form)


# --- ORDER VIEWS ---

class OrderListView(ListView):
    model = Order  # Здесь Django сам сделает select_related и prefetch_related в шаблоне или через get_queryset


class OrderDetailView(DetailView):
    model = Order


class OrderCreateView(CreateView):
    model = Order
    fields = "user", "products", "delivery_address"
    success_url = reverse_lazy("store:order_list")


class OrderUpdateView(UpdateView):
    model = Order
    fields = "user", "products", "delivery_address"

    def get_success_url(self):
        return reverse_lazy("store:order_detail", kwargs={"pk": self.object.pk})


class OrderDeleteView(DeleteView):
    model = Order
    success_url = reverse_lazy("store:order_list")

