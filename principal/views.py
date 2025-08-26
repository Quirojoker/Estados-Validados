from django.shortcuts import render#1
from .forms import ResultadosUsuariosForm#2

def tabla_resultados(request):#3
        if request.method=='POST':#4
            form=ResultadosUsuariosForm(request.POST)#5
            if form. is_valid():#6
                  form.save()#7
        
        else:
              form=ResultadosUsuariosForm()

        return render(request, 'tabla.html', {'form':form})#8

#1.importa una función de django para renderizar (o mostrar) plantillas HTML.

#2.importamos la clase de formulario del archivo forms.py

#3.define una función que recibe la solicitud del usuario.

#4.le dice a django: "si el usuario envio datos desde un formulario, ejecuta este bloque de codigo"

#5.el formulario django toma los datos que el usuario envio (request.POST)

#6.valida los datos que sean correctos (ej. que el lote no este vacío, que los nummeros sea números, etc.)

#7.le dice a django si los datos son validos, guarda automaticamente.

#8.Django toma la solicitud y muestra el archivo HTML que esta en la carpeta templates.

from .forms import EspecificacionesForm

def administrador_form(request):
      if request.method=='POST':
            form=EspecificacionesForm(request.POST)
            if form.is_valid():
                form.save()
      else:
            form=EspecificacionesForm()

      context={'form_admin':form}#9
      return render(request, 'administrador.html', context)#10

#9.estamos enviando el formulario a la plantilla HTML bajo la variable form_admin.

#10. esta función se encarga de mostrar la pagina del administrador.