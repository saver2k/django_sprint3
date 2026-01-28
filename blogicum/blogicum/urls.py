from django.conf import settings
from django.contrib import admin
from django.contrib.staticfiles.urls import staticfiles_urlpatterns
from django.urls import include, path

urlpatterns = [
    path('admin/', admin.site.urls),
    path('pages/', include('pages.urls')),
    path('', include('blog.urls')),
]

# ВАЖНО:
# Обычно runserver сам раздаёт /static/ при DEBUG=True
# (через django.contrib.staticfiles).
# Если по какой-то причине статика в dev не раздаётся (в Network видно 404),
# добавляем «страховочные» URL-паттерны ниже.
#
# Страховка для разработки: раздаём статику через finders.
# В проде так делать не нужно.
if settings.DEBUG:
    urlpatterns += staticfiles_urlpatterns()
