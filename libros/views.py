from django.http import HttpResponse
from .models import Libro
from django.shortcuts import render, redirect, get_object_or_404
from .models import Autor
from .forms import LibroForm, AutorForm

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

    return render(request, 'libros/listar.html', {
    'libros': ordenados,
    'total': libros.count(),
    'disponibles': disponibles.count(),
    'no_disponibles': no_disponibles.count(),
    'resultado': resultado
})


#crud libros

def crear_libro(request):
    form = LibroForm(request.POST or None)

    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('listar_libros')

    return render(request, 'libros/formulario.html', {'form': form})


def editar_libro(request, id):
    libro = get_object_or_404(Libro, id=id)
    form = LibroForm(request.POST or None, instance=libro)

    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('listar_libros')

    return render(request, 'libros/formulario.html', {'form': form})


def eliminar_libro(request, id):
    libro = get_object_or_404(Libro, id=id)

    if request.method == 'POST':
        libro.delete()
        return redirect('listar_libros')

    return render(request, 'libros/eliminar.html', {'objeto': libro})


#crud autores

def listar_autores(request):
    autores = Autor.objects.all()
    return render(request, 'libros/autores.html', {'autores': autores})


def crear_autor(request):
    form = AutorForm(request.POST or None)

    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('listar_autores')

    return render(request, 'libros/formulario.html', {'form': form})


def editar_autor(request, id):
    autor = get_object_or_404(Autor, id=id)
    form = AutorForm(request.POST or None, instance=autor)

    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('listar_autores')

    return render(request, 'libros/formulario.html', {'form': form})


def eliminar_autor(request, id):
    autor = get_object_or_404(Autor, id=id)

    if request.method == 'POST':
        autor.delete()
        return redirect('listar_autores')

    return render(request, 'libros/eliminar.html', {'objeto': autor})