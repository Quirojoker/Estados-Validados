from django.shortcuts import render#1
#from .forms import ResultadosUsuariosForm#2
from .models import Especificaciones#11
from django.db.models import Q #14 
from django.shortcuts import get_object_or_404#19
from django.http import HttpResponse#23
from django.shortcuts import redirect#25
from .models import ResultadosUsuarios#29
from django.contrib import messages#32
from django.contrib.auth.forms import UserChangeForm#39
from .forms import RegistroForm#40
from django.contrib.auth.decorators import login_required#42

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

@login_required
def administrador_form(request):
      if request.method=='POST':
            form=EspecificacionesForm(request.POST)
            if form.is_valid():
                form.save()
                messages.success(request, "Especificaciones guardadas correctamente")#33
            return redirect ('administrador')#34
      else:
            form=EspecificacionesForm()
      context={'form_admin':form}#9
      return render(request, '2.administrador.html', context)#10

#9.estamos enviando el formulario a la plantilla HTML bajo la variable form_admin.

#10. esta función se encarga de mostrar la pagina del administrador.

#11.importamos el modelo de especificaciones llamar la base de datos.

#12.esta linea dice a django busca en el modelo de especificaciones y traeme todos los objetos, el resultado se guarda en la variable especificaciones.

#13.le estamos pasando dos cosas a la plantilla: el formulario (form) y la lista de especificaiones.

@login_required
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
@login_required
def detalle_producto(request, id):#20
      especificacion=get_object_or_404(Especificaciones, id=id)#21
      context={'especificacion': especificacion}
      return render(request, '1.tabla.html', context)

#19.django que traiga la función para usarla.

#20.la fución recibe el 'id'.

#21. busca el objeto por su id o devuelve un error 404 si no lo encuentra.

#22. muestra la información de un solo producto.


#def guardar_resultados(request):#24
      #return HttpResponse ("¡Datos recibidos!")

#23. esta herramiente permite que tu vista le envie una respuesta simple de vuelta al navegador.

#24. esta función es una prueba para verificar si estan conectadas la urls y la views.


@login_required
def guardar_resultados(request, id):#26
      print(request.POST)
      print(request.POST.get('numero_registro'))
      if request.method=='POST':#27
            try:
                  especificacion=Especificaciones.objects.get(pk=id)#28

                  cumple_especificaciones_valor=False
                  if request.POST.get('cumple_especificaciones')=='SI':
                        cumple_especificaciones_valor=True

                  resultados=ResultadosUsuarios.objects.create(#30
                  especificacion=especificacion,#31

                  fecha_analisis=request.POST.get('fecha_analisis'),

                  lote=request.POST.get('lote'),

                  numero_registro=request.POST.get('numero_registro'),

                  columna_codigo=request.POST.get('columna_codigo'),

                  tiempo_retencion=request.POST.get('tiempo_retencion'),

                  factor_capacidad=request.POST.get('factor_capacidad'),

                  platos_teoricos=request.POST.get('platos_teoricos'),

                  asimetria=request.POST.get('asimetria'),

                  resolucion=request.POST.get('resolucion'),

                  precision=request.POST.get('precision'),

                  señal_ruido=request.POST.get('señal_ruido'),

                  relacion_pico_valle=request.POST.get('relacion_pico_valle'),

                  numero_secuencia=request.POST.get('numero_secuencia'),

                  observaciones=request.POST.get('observaciones'),

                  cumple_especificaciones=cumple_especificaciones_valor,

                  diligenciado_por=request.POST.get('diligenciado_por'),

                  revisado_por=request.POST.get('revisado_por'),
                  )
                  
                  return redirect('indice')
            
            except Especificaciones.DoesNotExist:
                  return HttpResponse("ERROR: la especificación no existe.", status=404)         
      return redirect('indice')

#25. envia al usuario a otra pagina despues que cpmplete una acción. envia al usuario  al pagina principal que por el momento es indice.

#26. la función de guardar resultados para que sepa cuando la url que funcipon tiene que llamar (request) es un objeto de django crea y contiene toda la información sobre la petición que hizo al navegador.

#27. este condicional se asegura que solo se procesar los datos que vienen de un formulario.

#28. se crea una variable y dentro de ella tomamos el modelo de especificaciones, objects.get el (ORM) este es un sistema mapeo objeto relacional su trabajo es traducir los comando de python.(pk=id) le dice a django que registro buscar pk es primary key (clave principal) es el nombre tecnico para el id unico de cada registro en la base de datos. y se guarda en una variable especificacion.

#29. importamos el archivo models con la clase resultados usuarios.

#30. esta intrucción le dice a django que cree un nuevo registro en la tabla de resultadosusuarios y lo guarde.

#31. esta linea hace la conexión. el nuevo registro de resultados que estoy creando pertenece al objeto de especificación que se encontro antes crea el vinculo de las dos tablas.

#32. esta linea importa el modulo messages.

#33. se agrega linea de codigo para mostrar un mensaje con exito.

#34. retornamos a la misma pagina.

@login_required
def lista_resultados_producto(request, id):
      especificacion=get_object_or_404(Especificaciones, pk=id)#35
      
      resultados=ResultadosUsuarios.objects.filter(especificacion=especificacion).order_by('fecha_analisis')#36

      context={
            'especificacion':especificacion,
            'resultados':resultados            
            }#37
      
      return render(request, '4.lista_resultados.html', context)#38

#35. esta linea busca el objeto especificaciones qeu corresponde al id de la URL. si no la encuentra sale error 404.

#36. esto es para filtrar para evitar que otros productos se filtren y se organicen por orden de fecha de analisis.

#37. preparar los datos para enviar a la plantilla.

#38. renderiza (muestra) la pnatilla HTML y le pasa los datos.

def registro(request):
    if request.method == 'POST':
        form = RegistroForm(request.POST)
        if form.is_valid():
            form.save()
            username=form.cleaned_data.get('username')
            messages.success(request, f'¡Cuenta creada para {username}! Ya puedes iniciar sesión.')
            return redirect('login') #41 
        else:
             messages.error(request, 'Error al registrar la cuenta. Revisa los datos e intenta de nuevo')
    else:
        form = RegistroForm()

    context = {'form': form}
    return render(request, 'registration/register.html', context)

#39. el formulario creado en forms.py.
#40. importamos el formulario de registro.
#41. Redirige al usuario a la página de inicio de sesión.

