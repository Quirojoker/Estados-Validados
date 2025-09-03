#formulario para el usuario
from django import forms#1
from .models import ResultadosUsuarios#2
from django.contrib.auth.forms import UserCreationForm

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
        widgets={
            'nombre_metodologia': forms.TextInput(attrs={'class': 'form-control', 'placeholder':'Nombre de la Metodologia' }),

            'codigo_tecnica': forms.TextInput(attrs={'class': 'form-control', 'placeholder':'Código de Técnica' }),

            'codigo_validacion': forms.TextInput(attrs={'class': 'form-control', 'placeholder':'Codigo de Validación' }),

            'tipo_analisis': forms.Select(attrs={'class': 'form-control'}),

            'principio_activo': forms.TextInput(attrs={'class': 'form-control', 'placeholder':'Principio Activo'}),

            'metodo_cuantificacion': forms.Select(attrs={'class': 'form-control', 'placeholder':'Método de Cuantificación'}),

            'fecha_validacion': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),

            'tiempo_de_retencion': forms.TextInput(attrs={'class': 'form-control', 'placeholder':'min - max'}),

            'factor_de_capacidad': forms.TextInput(attrs={'class': 'form-control', 'placeholder':'>='}),

            'platos_teoricos': forms.TextInput(attrs={'class': 'form-control', 'placeholder':'>='}),

            'asimetria':forms.TextInput(attrs={'class': 'form-control', 'placeholder': '>='}),

            'resolucion':forms.TextInput(attrs={'class': 'form-control', 'placeholder': '>='}),

            'precision_del_sistema':forms.TextInput(attrs={'class': 'form-control', 'placeholder': '<=2.0'}),

            'señal_ruido':forms.TextInput(attrs={'class': 'form-control', 'placeholder': '>='}),

            'relacion_pico_valle':forms.TextInput(attrs={'class': 'form-control', 'placeholder': '>='}),
            }
        
        
class RegistroForm(UserCreationForm):
    email=forms.EmailField(label='Correo Electrónico')

    class Meta(UserCreationForm.Meta):
        fields=UserCreationForm.Meta.fields + ('email',)