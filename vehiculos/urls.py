from django.urls import path
from . import views

# Aquí defino las rutas específicas de mi aplicación de vehículos.
urlpatterns = [
    path('', views.index, name='index'),
    path('agregar/', views.agregar_vehiculo, name='agregar_vehiculo'),
]