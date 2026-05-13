from django.urls import path
from .views import (
    MyLogoutView,
    set_cookie_view, get_cookie_view,
    set_session_view, get_session_view
)
from django.contrib.auth.views import LoginView
from django.urls import path
from .views import RegisterView, MyLogoutView, LoginView

# модуль 12
from django.contrib.auth.views import LoginView
from .views import ProfileDetailView, ProfileUpdateView

app_name = "myauth"

urlpatterns = [
    path("login/",
         LoginView.as_view(
             template_name="myauth/login.html",
             redirect_authenticated_user=True
         ),
         name="login"),
    path("logout/", MyLogoutView.as_view(), name="logout"),

    path("cookie/set/", set_cookie_view, name="cookie_set"),
    path("cookie/get/", get_cookie_view, name="cookie_get"),

    path("session/set/", set_session_view, name="session_set"),
    path("session/get/", get_session_view, name="session_get"),
    path("login/", LoginView.as_view(template_name="myauth/login.html", redirect_authenticated_user=True),
         name="login"),
    path("logout/", MyLogoutView.as_view(), name="logout"),
    path("register/", RegisterView.as_view(), name="register"),

    # модуль 12
    # Для страницы "Обо мне" (pk — это ID профиля)
    path("profile/<int:pk>/", ProfileDetailView.as_view(), name="about-me"),
    path("profile/<int:pk>/update/", ProfileUpdateView.as_view(), name="profile-update"),
]
