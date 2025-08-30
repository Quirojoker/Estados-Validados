from django.contrib import admin
from .models import Especificaciones
from .models import ResultadosUsuarios

admin.site.register(Especificaciones)

admin.site.register(ResultadosUsuarios)


#el modelo de especificaciones se debe registrar en el panel de administración de Django asi se pueden ver los datos guardados.
