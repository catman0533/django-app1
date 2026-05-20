"""
URL configuration for mysite project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
# модуль 15
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView

urlpatterns = [
    path('admin/', admin.site.urls),

    path('shop/', include('shopapp.urls')),
    path("request/", include("requestdataapp.urls")),
    path('store/', include('store.urls')),
    path('accounts/', include('myauth.urls')),
    # поменяли с  auth  на  accounts
]
# модуль 12
from django.conf import settings
from django.conf.urls.static import static

# Добавь это в самый низ после urlpatterns
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

# модуль 13
from django.conf import settings
from django.conf.urls.static import static
from django.conf.urls.i18n import i18n_patterns
from django.contrib import admin
from django.urls import path, include

# Базовые пути
urlpatterns = [
    path('i18n/', include('django.conf.urls.i18n')), # Переключатель языков
]
# Пути с поддержкой перевода
urlpatterns += i18n_patterns(
    path('admin/', admin.site.urls),
    path('shop/', include('shopapp.urls')),
    path('auth/', include('myauth.urls')),
    path('blog/', include('blogapp.urls')), # Добавляем маршруты блога сюда

# ПЕРЕНЕСИТЕ СЮДА эти две строки:
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
    path('api/docs/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
)
# Раздача картинок в режиме разработки
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

