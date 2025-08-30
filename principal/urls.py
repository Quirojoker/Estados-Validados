






from django.urls import path
from . import views

urlpatterns = [
    #path('', views.tabla_resultados, name='tabla_resultados'),

    path('', views.indice_productos, name='indice'),

    path('administrador/', views.administrador_form, name='administrador'),

    path('detalle/<int:id>/', views.detalle_producto,name='detalle_producto'),#1

    path('guardar_resultados/<int:id>', views.guardar_resultados, name='guardar_resultados'),#2
]

#1. el <int:id> es un marcador ue captura el numero del producto y se lo pasa a la función.

#2. la url para guardar los resultados



#objetivos del paso 4

#lista de los objetivos del "Paso 4":

#objetivo 1: Añadir validación al formulario para campos obligatorios. Si un campo como el número de registro (numero_registro) no se llena, no se debe permitir el envío del formulario.

#Objetivo 2: Mejorar la experiencia de usuario en el panel de administrador.

#Objetivo 3: Hacer que los resultados sean visibles y editables en el panel de administrador.

#Objetivo 4: Crear una nueva URL para acceder a la página que mostrará la lista de resultados.

#Objetivo 5: Escribir una nueva función de vista en tu archivo views.py.

#Objetivo 6: Crear una nueva plantilla HTML para mostrar los datos en una tabla.

#Objetivo 7: Agregar un enlace en la página principal para que puedas navegar a esta nueva página con la lista de resultados.

