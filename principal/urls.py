from django.urls import path
from . import views

urlpatterns = [
    path('', views.tabla_resultados, name='tabla_resultados'),
    path('administrador/', views.administrador_form, name='administrador'),
    path('indice/', views.indice_productos, name='indice'),
]