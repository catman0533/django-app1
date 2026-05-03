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

