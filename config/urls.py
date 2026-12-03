from django.contrib import admin
from django.urls import path
from principal.views import inicio, acerca, contacto

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', inicio, name='inicio'),
    path('acerca/', acerca, name='acerca'),
    path('contacto/', contacto, name='contacto'),
]