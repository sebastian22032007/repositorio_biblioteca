from django.urls import path
from . import views

urlpatterns = [
    path('', views.listar_socios, name='listar_socios'),
    path('prestamos/', views.listar_prestamos, name='listar_prestamos'),
]