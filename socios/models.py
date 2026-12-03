from django.db import models
from libros.models import Persona, Libro


class Socio(Persona):

    documento = models.CharField(max_length=20)
    correo = models.EmailField()

    def descripcion(self):
        return f"Socio: {self.nombre}, Documento: {self.documento}"


class Prestamo(models.Model):
    socio = models.ForeignKey(Socio, on_delete=models.CASCADE)
    libro = models.ForeignKey(Libro, on_delete=models.CASCADE)
    fecha_prestamo = models.DateTimeField()
    fecha_devolucion = models.DateTimeField()