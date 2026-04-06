from django.contrib import admin
from .models import Vehiculo

# Personalizo cómo quiero que se vea mi modelo en el panel de administrador.
class VehiculoAdmin(admin.ModelAdmin):
    list_display = ('marca', 'modelo', 'categoria', 'precio') # Columnas visibles
    search_fields = ('marca', 'modelo') # Agrego una barra de búsqueda
    list_filter = ('categoria',) # Agrego filtros laterales

# Finalmente, registro mi modelo junto con su configuración personalizada.
admin.site.register(Vehiculo, VehiculoAdmin)