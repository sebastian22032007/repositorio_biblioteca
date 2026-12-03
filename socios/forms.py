from django import forms
from .models import Socio, Prestamo


class SocioForm(forms.ModelForm):
    class Meta:
        model = Socio
        fields = ['nombre', 'documento', 'correo']


class PrestamoForm(forms.ModelForm):
    class Meta:
        model = Prestamo
        fields = ['socio', 'libro', 'fecha_prestamo', 'fecha_devolucion']