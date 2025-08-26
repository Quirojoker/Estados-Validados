#importamos la biblioteca de formularios de Django
from django import forms 
from .models import ResultadosUsuarios
#importamos el modelo de resultadousuarios que se creo en modelos models.py.

#se crea una clase de formulario que hereda de modelform.esto le dice a django que este formulario esta directamente relacionado con un modelo de las base de datos.
class ResultadosUsuariosForm(forms.ModelForm):
    class Meta:#en esta subclase, le decimos a django que modelo usar y que campos queremos incluir en el formulario
        model=ResultadosUsuarios
        fields='__all__'