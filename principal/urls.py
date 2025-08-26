from django.urls import path
from . import views

urlpatterns = [
    path('', views.tabla_resultados, name='tabla_resultados'),
    path('admninistrador/', views.administrador_form, name='administrador'),
]