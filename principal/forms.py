#formulario para el usuario
from django import forms#1
from .models import ResultadosUsuarios#2

class ResultadosUsuariosForm(forms.ModelForm):#3
    class Meta:#4
        model=ResultadosUsuarios
        fields='__all__'

#1.importamos la biblioteca de formularios de Django.

#2.importamos el modelo de resultadousuarios que se creo en modelos models.py.

#3.se crea una clase de formulario que hereda de modelform.esto le dice a django que este formulario esta directamente relacionado con un modelo de las base de datos.

#4.en esta subclase, le decimos a django que modelo usar y que campos queremos incluir en el formulario.


#formulario para el administrador
from .models import Especificaciones

class EspecificacionesForm(forms.ModelForm):
    class Meta:
        model=Especificaciones
        fields='__all__'