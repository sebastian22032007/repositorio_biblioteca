from django.db import models


class Persona(models.Model):
    nombre = models.CharField(max_length=100)


class Autor(Persona):

    nacionalidad = models.CharField(max_length=50)

    def descripcion(self):
        return f"Autor: {self.nombre}, Nacionalidad: {self.nacionalidad}"


class Libro(models.Model):
    titulo = models.CharField(max_length=150)
    isbn = models.CharField(max_length=20)
    anio_publicacion = models.IntegerField()
    disponible = models.BooleanField(default=True)

    autor = models.ForeignKey(Autor, on_delete=models.CASCADE)