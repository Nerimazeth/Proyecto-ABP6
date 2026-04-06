from django import forms
from .models import Vehiculo

# Creo un formulario basado directamente en mi modelo Vehiculo. 
# Esto me ahorra escribir cada campo manualmente.
class VehiculoForm(forms.ModelForm):
    class Meta:
        model = Vehiculo
        fields = '__all__' # Indico que quiero usar todos los campos del modelo.
        widgets = {
            # Le agrego clases de Bootstrap para que el formulario se vea presentable.
            'marca': forms.TextInput(attrs={'class': 'form-control'}),
            'modelo': forms.TextInput(attrs={'class': 'form-control'}),
            'carroceria': forms.TextInput(attrs={'class': 'form-control'}),
            'motor': forms.TextInput(attrs={'class': 'form-control'}),
            'categoria': forms.TextInput(attrs={'class': 'form-control'}),
            'precio': forms.NumberInput(attrs={'class': 'form-control'}),
        }