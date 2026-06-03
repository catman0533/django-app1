from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.conf.urls.i18n import i18n_patterns

# Импорты для документации API, карты сайта и фида товаров
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView
from django.contrib.sitemaps.views import sitemap
from shopapp.sitemaps import ShopSitemap
from shopapp.views import LatestProductsFeed  # Импортируем фид из views, куда мы его добавили

# Настройка карты сайта (Sitemap)
sitemaps = {
    "products": ShopSitemap,
}

# 1. БАЗОВЫЕ МАРШРУТЫ (Без префиксов языков, строго в корне сайта)
urlpatterns = [
    # Переключатель языков (модуль 13)
    path('i18n/', include('django.conf.urls.i18n')),

    # Карта сайта строго в корне проекта (модуль 18)
    path("sitemap.xml", sitemap, {"sitemaps": sitemaps}, name="django.contrib.sitemaps.views.sitemap"),

    # Ваши остальные системные приложения
    path("request/", include("requestdataapp.urls")),
    path('store/', include('store.urls')),
    path('accounts/', include('myauth.urls')),
]

# 2. МАРШРУТЫ С ПОДДЕРЖКОЙ ПЕРЕВОДА (Внутри i18n_patterns с префиксами /ru/, /en/)
urlpatterns += i18n_patterns(
    path('admin/', admin.site.urls),
    path('shop/', include('shopapp.urls')),
    path('auth/', include('myauth.urls')),
    path('blog/', include('blogapp.urls')),

    # Модуль 18: Фид последних товаров
    path("products/latest/feed/", LatestProductsFeed(), name="products_feed"),

    # Модуль 15: Документация API Spectacular
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
    path('api/docs/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
)

# 3. МЕДИА-ФАЙЛЫ (Раздача картинок в режиме разработки — модули 12 и 13)
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

# 4. ДЕБАГ-ПАНЕЛЬ (Подключение Django Debug Toolbar в самом конце — модуль 17)
if settings.DEBUG:
    import debug_toolbar

    urlpatterns = [
                      path('__debug__/', include(debug_toolbar.urls)),
                  ] + urlpatterns

# модуль 20
from django.conf import settings
from django.conf.urls.static import static
from django.contrib.staticfiles.urls import staticfiles_urlpatterns

# Этот блок принудительно заставит Django отдавать статику в Docker
urlpatterns += staticfiles_urlpatterns()

if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
