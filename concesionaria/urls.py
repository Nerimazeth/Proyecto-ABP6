from django.contrib import admin
from django.urls import path, include

# Conecto las rutas de mi app 'vehiculos' y las rutas de autenticación nativas de Django al proyecto principal.
urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('vehiculos.urls')),
    path('cuentas/', include('django.contrib.auth.urls')), # Rutas para login/logout automático
]