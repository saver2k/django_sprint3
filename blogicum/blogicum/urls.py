from django.contrib import admin
from django.urls import include, path

# ВАЖНО:
# Обычно runserver сам раздаёт /static/ при DEBUG=True (через django.contrib.staticfiles).
# Но если по какой-то причине статика в dev не раздаётся (в Network видно 404 на /static/...)
# — добавляем «страховочные» URL-паттерны ниже.
from django.conf import settings
from django.contrib.staticfiles.urls import staticfiles_urlpatterns

urlpatterns = [
    path('admin/', admin.site.urls),
    path('pages/', include('pages.urls')),
    path('', include('blog.urls')),
]

# Страховка для разработки: раздаём статику через finders.
# В проде так делать не нужно.
if settings.DEBUG:
    urlpatterns += staticfiles_urlpatterns()
