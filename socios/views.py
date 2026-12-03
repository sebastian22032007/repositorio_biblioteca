from django.shortcuts import render
from .models import Socio

def listar_socios(request):
    socios = Socio.objects.all()
    return render(request, 'socios/socios.html', {'socios': socios})