
from django.urls import path #importa rutas
from . import views

urlpatterns = [
    path('', views.hola_mundo, name='hola_mundo'),
]

