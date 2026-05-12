from django.test import TestCase
from django.urls import reverse
from django.contrib.auth.models import User, Permission
from .models import Order


class OrderDetailViewTestCase(TestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        # Создаем обычного пользователя
        cls.user = User.objects.create_user(username="testuser", password="password")

        # Находим разрешение на просмотр заказа именно в shopapp
        try:
            permission = Permission.objects.get(
                codename="view_order",
                content_type__app_label="shopapp",
            )
            cls.user.user_permissions.add(permission)
        except Permission.DoesNotExist:
            # Если в тестовой БД права еще не созданы, даем права суперюзера
            cls.user.is_superuser = True
            cls.user.save()

    @classmethod
    def tearDownClass(cls):
        cls.user.delete()
        super().tearDownClass()

    def setUp(self):
        # Вход пользователя и создание заказа перед каждым тестом
        self.client.login(username="testuser", password="password")
        self.order = Order.objects.create(
            delivery_address="ул. Пушкина, 10",
            promocode="SALE2024",
            user=self.user
        )

    def tearDown(self):
        # Удаление заказа после каждого теста
        self.order.delete()

    def test_order_details(self):
        # Проверка получения заказа
        response = self.client.get(reverse("shopapp:order_details", kwargs={"pk": self.order.pk}))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, self.order.delivery_address)
        self.assertContains(response, self.order.promocode)
        self.assertEqual(response.context["order"].pk, self.order.pk)


class OrdersExportTestCase(TestCase):
    # Загружаем данные из фикстуры
    fixtures = ["orders-fixture.json"]

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        # Создаем staff пользователя с уникальным именем 'admin_tester'
        cls.admin = User.objects.create_user(
            username="admin_tester",
            password="password",
            is_staff=True
        )

    @classmethod
    def tearDownClass(cls):
        cls.admin.delete()
        super().tearDownClass()

    def setUp(self):
        # Вход под созданным админом
        self.client.login(username="admin_tester", password="password")

    def test_get_orders_export(self):
        # Проверка выгрузки в JSON
        response = self.client.get(reverse("shopapp:orders-export"))

        self.assertEqual(response.status_code, 200)

        data = response.json()
        self.assertIn("orders", data)

        # Если в JSON есть заказы, проверяем поля первого из них
        if data["orders"]:
            first_order = data["orders"][0]
            self.assertIn("pk", first_order)
            self.assertIn("delivery_address", first_order)
            self.assertIn("promocode", first_order)
            self.assertIn("user", first_order)
            self.assertIn("products", first_order)

