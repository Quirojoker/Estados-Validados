from django.shortcuts import render#1
#from .forms import ResultadosUsuariosForm#2
from .models import Especificaciones#11
from django.db.models import Q #14 
from django.shortcuts import get_object_or_404#19

#def tabla_resultados(request):#3
        #if request.method=='POST':#4
            #form=ResultadosUsuariosForm(request.POST)#5
            #if form. is_valid():#6
                  #form.save()#7
        
        #else:
              #form=ResultadosUsuariosForm()  

        #especificaciones=Especificaciones.objects.all()#12
        #context={'form':form, 'especificaiones':especificaciones}#13

      

        #return render(request, '1.tabla.html', context)#8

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
      return render(request, '2.administrador.html', context)#10

#9.estamos enviando el formulario a la plantilla HTML bajo la variable form_admin.

#10. esta función se encarga de mostrar la pagina del administrador.

#11.importamos el modelo de especificaciones llamar la base de datos.

#12.esta linea dice a django busca en el modelo de especificaciones y traeme todos los objetos, el resultado se guarda en la variable especificaciones.

#13.le estamos pasando dos cosas a la plantilla: el formulario (form) y la lista de especificaiones.

def indice_productos(request):#3
      query=request.GET.get('q')#15
      especificaciones=Especificaciones.objects.all()#12

      if query:#16
            especificaciones=Especificaciones.objects.filter(
            Q(codigo_tecnica__icontains=query) |
            Q(nombre_metodologia__icontains=query)
            )#17
      context={'especificaciones':especificaciones, 'query':query}#18
      return render(request, '3.indice.html', context)#8

#14.importamos Q para poder hacer busquedas que revisen varios campos a la vez.

#15.obtiene el texto que el usuario escribio en la barra de busquedad.en indice.html se agrego name="q".

#16.revisa la variable query tiene algún texto. si es asi ejecuta la siguiente linea.

#17.aca django filtra la base de datos. busca si el texto del campo codigo de tecnica contiene la palabra que el usuario escribió. el i en contains hace que la bussqueda no distinga entre mayusculas y minusculas, el | barra vertical significa "o" en django. esto nos permite buscar ¿en múltiples campos.

#18.se agrega la variable query al contexto para que podamos usarla en html si queremos.

def detalle_producto(request, id):#20
      especificacion=get_object_or_404(Especificaciones, id=id)#21
      context={'especificacion': especificacion}
      return render(request, '1.tabla.html', context)

#19.django que traiga la función para usarla.

#20.la fución recibe el 'id'.

#21. busca el objeto por su id o devuelve un error 404 si no lo encuentra.

#22. muestra la información de un solo producto.

