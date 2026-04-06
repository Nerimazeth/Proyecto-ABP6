from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Vehiculo
from .forms import VehiculoForm

def index(request):
    # Obtengo todos los vehículos de la base de datos para mostrarlos en la página principal.
    vehiculos = Vehiculo.objects.all()
    contexto = {
        'vehiculos': vehiculos
    }
    # Renderizo la plantilla index.html enviándole los datos.
    return render(request, 'vehiculos/index.html', contexto)

# Protejo esta vista: solo los usuarios logueados pueden agregar vehículos.
@login_required 
def agregar_vehiculo(request):
    # Verifico si el usuario está enviando datos (POST) o solo abriendo el formulario (GET).
    if request.method == 'POST':
        form = VehiculoForm(request.POST)
        # Si los datos son válidos, los guardo en la base de datos y redirijo al inicio.
        if form.is_valid():
            form.save()
            return redirect('index')
    else:
        # Si es GET, simplemente le muestro un formulario vacío.
        form = VehiculoForm()
    
    contexto = {'form': form}
    return render(request, 'vehiculos/agregar.html', contexto)