from django.contrib.auth.views import LoginView, LogoutView
from django.http import HttpRequest, HttpResponse
from django.shortcuts import render
from django.urls import reverse_lazy

from django.urls import reverse_lazy
from django.views.generic import CreateView
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.views import LoginView, LogoutView
from .models import Profile

# Наследник LogoutView для изменения перенаправления
class MyLogoutView(LogoutView):
    next_page = reverse_lazy("myauth:login")

# COOKIES
def set_cookie_view(request: HttpRequest):
    response = HttpResponse("Cookie установлена!")
    response.set_cookie("user_color", "blue", max_age=3600) # на 1 час
    return response

def get_cookie_view(request: HttpRequest):
    # Чтение с дефолтным значением 'green'
    color = request.COOKIES.get("user_color", "green")
    return HttpResponse(f"Ваш цвет из куки: {color}")

# SESSIONS
def set_session_view(request: HttpRequest):
    request.session["username"] = "Alice"
    return HttpResponse("Сессия установлена!")

def get_session_view(request: HttpRequest):
    # Чтение с дефолтным значением 'Anonymous'
    username = request.session.get("username", "Anonymous")
    return HttpResponse(f"Имя из сессии: {username}")

class RegisterView(CreateView):
    form_class = UserCreationForm
    template_name = "myauth/register.html"
    success_url = reverse_lazy("myauth:login")

    def form_valid(self, form):
        response = super().form_valid(form)
        Profile.objects.create(user=self.object) # Создаем профиль при регистрации
        return response


# модуль 12

from django.views.generic import DetailView, UpdateView, ListView
from django.contrib.auth.mixins import UserPassesTestMixin
from .models import Profile
from django.contrib.auth.models import User

# Просмотр профиля
class ProfileDetailView(DetailView):
    model = Profile
    template_name = "myAuth/about_me.html"
    context_object_name = "profile"

# Редактирование аватарки (с проверкой прав)
from django.urls import reverse_lazy
from django.contrib.auth.mixins import UserPassesTestMixin
from django.views.generic import UpdateView
from .models import Profile  # или ваш путь к модели

# Редактирование аватарки (с проверкой прав)
class ProfileUpdateView(UserPassesTestMixin, UpdateView):
    model = Profile
    fields = ["avatar"]
    template_name = "myAuth/profile_form.html"

    # Куда отправить пользователя после успешного сохранения аватарки
    def get_success_url(self):
        return reverse_lazy('myauth:about_me', kwargs={'pk': self.object.pk})

    # Это и есть проверка: админ ты или хозяин?
    def test_func(self):
        profile = self.get_object()
        return self.request.user.is_staff or self.request.user == profile.user





