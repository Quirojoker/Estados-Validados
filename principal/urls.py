from django.urls import path
from . import views

urlpatterns = [
    #path('', views.tabla_resultados, name='tabla_resultados'),

    path('', views.indice_productos, name='indice'),

    path('administrador/', views.administrador_form, name='administrador'),

    path('detalle/<int:id>/', views.detalle_producto,name='detalle_producto'),#1

    path('guardar_resultados/<int:id>', views.guardar_resultados, name='guardar_resultados'),#2

    path('resultados/<int:id>', views.lista_resultados_producto, name='lista_resultados_producto' ),#3
]

#1. el <int:id> es un marcador ue captura el numero del producto y se lo pasa a la función.

#2. la url para guardar los resultados.

#3. la url para lista de resultados de producto.