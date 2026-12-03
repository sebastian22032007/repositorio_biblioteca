from django.http import HttpResponse
from .models import Libro


def listar_libros(request):

    libros = Libro.objects.all()

    disponibles = Libro.objects.filter(disponible=True)

    no_disponibles = Libro.objects.exclude(disponible=True)

    ordenados = Libro.objects.order_by('titulo')

    libro_id = request.GET.get('id')

    if libro_id:
        try:
            libro = Libro.objects.get(id=libro_id)
            resultado = f"Libro encontrado: {libro.titulo}"
        except Libro.DoesNotExist:
            resultado = "Libro no encontrado"
    else:
        resultado = "No se solicitó un libro específico"

    return HttpResponse(
        f"Total: {libros.count()} | "
        f"Disponibles: {disponibles.count()} | "
        f"No disponibles: {no_disponibles.count()} | "
        f"Ordenados: {ordenados.count()} | "
        f"{resultado}"
    )