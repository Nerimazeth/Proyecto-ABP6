from django.db import models

class Vehiculo(models.Model):
    # Aquí defino los campos de mi modelo de vehículo con sus respectivos tipos de datos.
    marca = models.CharField(max_length=50, verbose_name="Marca del Vehículo")
    modelo = models.CharField(max_length=50, verbose_name="Modelo")
    carroceria = models.CharField(max_length=50, verbose_name="Tipo de Carrocería")
    motor = models.CharField(max_length=50, verbose_name="Motor (ej. 1.6L, Eléctrico)")
    categoria = models.CharField(max_length=50, verbose_name="Categoría")
    precio = models.IntegerField(verbose_name="Precio (USD)")

    def __str__(self):
        # Esta función me ayuda a que el vehículo se lea de forma amigable en el panel de administración.
        return f"{self.marca} {self.modelo} - ${self.precio}"