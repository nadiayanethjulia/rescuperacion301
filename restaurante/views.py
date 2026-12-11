from django.shortcuts import render
from .models import Plato

# Create your views here.

def lista_platos(request):
    # Obtenemos todos los platos de la base de datos
    platos = Plato.objects.all()
    # Renderizamos la plantilla pasando el contexto
    return render(request, 'lista_platos.html', {'platos': platos})