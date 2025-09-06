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
import pandas as pd#43
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, Border, Side, PatternFill
from openpyxl.utils import get_column_letter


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

#42. importamos el login required

@login_required
def descargar_excel(request, id):
    # 1. Obtener los datos del producto
    especificacion = get_object_or_404(Especificaciones, pk=id)
    
    # 2. Obtener los datos de la tabla de resultados
    resultados = ResultadosUsuarios.objects.filter(especificacion=especificacion).order_by('fecha_analisis')

    # 3. Crear el libro de trabajo de Excel y la hoja
    wb = Workbook()
    ws = wb.active
    ws.title = "Informe de Análisis"

    # Definir el estilo de borde para las celdas
    thin_border = Border(left=Side(style='thin'), 
                         right=Side(style='thin'), 
                         top=Side(style='thin'), 
                         bottom=Side(style='thin'))
    
    header_fill = PatternFill(start_color="D3D3D3", end_color="D3D3D3", fill_type="solid")
    blue_fill = PatternFill(start_color="4682B4", end_color="4682B4", fill_type="solid")
    light_blue_fill = PatternFill(start_color="ADD8E6", end_color="ADD8E6", fill_type="solid")
    red_fill = PatternFill(start_color="FFD700", end_color="FFD700", fill_type="solid")
    yellow_fill=PatternFill(start_color="FFD700", end_color="FFD700", fill_type="solid")
    
    # 4. Construir y estilizar el encabezado (la información del producto)
    
    # Título principal
    ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=17)
    ws['A1'] = "ESTADO VALIDADO"
    ws['A1'].font = Font(bold=True)
    ws['A1'].alignment = Alignment(horizontal='center', vertical='center')
    ws['A1'].fill=header_fill

    # Fila 2
    ws.merge_cells(start_row=2, start_column=1, end_row=2, end_column=2)
    ws['A2'] = "NOMBRE DE LA METODOLOGIA"
    ws['A2'].font = Font(bold=True)
    ws['A2'].fill= blue_fill
    ws.merge_cells(start_row=2, start_column=3, end_row=2, end_column=17)
    ws['C2'] = especificacion.nombre_metodologia
    ws['C2'].fill = light_blue_fill

    
    
    # Fila 3
    ws.merge_cells(start_row=3, start_column=1, end_row=3, end_column=2)
    ws['A3'] = "CÓDIGO TECNICA"
    ws['A3'].font = Font(bold=True)
    ws['A3'].fill= blue_fill
    ws.merge_cells(start_row=3, start_column=3, end_row=3, end_column=8)
    ws['C3'] = especificacion.codigo_tecnica
    ws['C3'].fill = light_blue_fill
    ws.merge_cells(start_row=3, start_column=9, end_row=3, end_column=10)
    ws['I3'] = "PRINCIPIO ACTIVO"
    ws['I3'].font = Font(bold=True)
    ws['I3'].fill = blue_fill 
    ws.merge_cells(start_row=3, start_column=11, end_row=3, end_column=17)
    ws['K3'] = especificacion.principio_activo
    ws['K3'].fill = light_blue_fill
    
    # Fila 4
    ws.merge_cells(start_row=4, start_column=1, end_row=4, end_column=2)
    ws['A4'] = "CÓDIGO DE VALIDACIÓN"
    ws['A4'].font = Font(bold=True)
    ws['A4'].fill= blue_fill
    ws.merge_cells(start_row=4, start_column=3, end_row=4, end_column=8)
    ws['C4'] = especificacion.codigo_validacion
    ws['C4'].fill = light_blue_fill
    ws.merge_cells(start_row=4, start_column=9, end_row=4, end_column=10)
    ws['I4'] = "METODO DE CUANTIFICACIÓN"
    ws['I4'].font = Font(bold=True)
    ws['I4'].fill = blue_fill
    ws.merge_cells(start_row=4, start_column=11, end_row=4, end_column=17)
    ws['K4'] = especificacion.metodo_cuantificacion
    ws['K4'].fill = light_blue_fill

    # Fila 5
    ws.merge_cells(start_row=5, start_column=1, end_row=5, end_column=2)
    ws['A5'] = "TIPO DE ANÁLISIS"
    ws['A5'].font = Font(bold=True)
    ws['A5'].fill = blue_fill
    ws.merge_cells(start_row=5, start_column=3, end_row=5, end_column=8)
    ws['C5'] = especificacion.tipo_analisis
    ws['C5'].fill = light_blue_fill
    ws.merge_cells(start_row=5, start_column=9, end_row=5, end_column=10)
    ws['I5'] = "FECHA DE VALIDACIÓN"
    ws['I5'].font = Font(bold=True)
    ws['I5'].fill = blue_fill
    ws.merge_cells(start_row=5, start_column=11, end_row=5, end_column=17)
    if especificacion.fecha_validacion:
        ws['K5'] = especificacion.fecha_validacion.strftime("%d %b %Y")
        ws['K5'].fill = light_blue_fill

    # Fila 6 y 7 (encabezados de la tabla de resultados)
    ws.merge_cells(start_row=6, start_column=1, end_row=9, end_column=1)
    ws['A6'] = "FECHA DE ANÁLISIS"
    ws['A6'].alignment = Alignment(horizontal='center', vertical='center')
    ws['A6'].font = Font(bold=True)
    ws['A6'].fill = blue_fill
    ws.merge_cells(start_row=6, start_column=2, end_row=9, end_column=2)
    ws['B6'] = "LOTE"
    ws['B6'].alignment = Alignment(horizontal='center', vertical='center')
    ws['B6'].font = Font(bold=True)
    ws['B6'].fill = blue_fill
    ws.merge_cells(start_row=6, start_column=3, end_row=9, end_column=3)
    ws['C6'] = "NÚMERO DE REGISTRO"
    ws['C6'].alignment = Alignment(horizontal='center', vertical='center')
    ws['C6'].font = Font(bold=True)
    ws['C6'].fill= blue_fill
    ws.merge_cells(start_row=6, start_column=4, end_row=9, end_column=4)
    ws['D6'] = "COLUMNA/CÓDIGO DE COLUMNA"
    ws['D6'].alignment = Alignment(horizontal='center', vertical='center')
    ws['D6'].font = Font(bold=True)
    ws['D6'].fill= blue_fill
    
    ws.merge_cells(start_row=6, start_column=5, end_row=6, end_column=12)
    ws['E6'] = "CONDICIONES DEL METODO"
    ws['E6'].alignment = Alignment(horizontal='center', vertical='center')
    ws['E6'].font = Font(bold=True)
    ws['E6'].fill = blue_fill
    ws['E7'] = "TIEMPO DE RETENCIÓN"
    ws['E7'].fill = blue_fill
    ws['F7'] = "FACTOR DE CAPACIDAD"
    ws['F7'].fill = blue_fill
    ws['G7'] = "PLATOS TEÓRICOS"
    ws['G7'].fill = blue_fill
    ws['H7'] = "ASIMETRÍA"
    ws['H7'].fill = blue_fill
    ws['I7'] = "RESOLUCIÓN (Rs)"
    ws['I7'].fill = blue_fill
    ws['J7'] = "PRECISIÓN DEL SISTEMA (RSD) STD1"
    ws['J7'].fill = blue_fill
    ws['K7'] = "SEÑAL RUIDO"
    ws['K7'].fill = blue_fill
    ws['L7'] = "RELACIÓN PICO VALLE"
    ws['L7'].fill = blue_fill

    ws.merge_cells(start_row=8, start_column=5, end_row=8, end_column=12)
    ws['E8'] ='ESPECIFICACIONES DEL METODO'
    ws['E8'].alignment = Alignment(horizontal='center', vertical='center')
    ws['E8'].font = Font(bold=True)
    ws['E8'].fill = blue_fill
    ws['E9'] = especificacion.tiempo_de_retencion
    ws['E9'].fill = yellow_fill
    ws['F9'] = especificacion.factor_de_capacidad
    ws['F9'].fill= yellow_fill
    ws['G9'] = especificacion.platos_teoricos
    ws['G9'].fill = yellow_fill
    ws['H9'] = especificacion.asimetria
    ws['H9'].fill = yellow_fill
    ws['I9'] =  especificacion.resolucion
    ws['I9'].fill = yellow_fill
    ws['J9'] = especificacion.precision_del_sistema
    ws['J9'].fill = yellow_fill
    ws['K9'] = especificacion.señal_ruido
    ws['K9'].fill = yellow_fill
    ws['L9'] = especificacion.relacion_pico_valle
    ws['L9'].fill = yellow_fill 

    
    ws.merge_cells(start_row=6, start_column=13, end_row=9, end_column=13)
    ws['M6'] = "NÚMERO DE SECUENCIA"
    ws['M6'].alignment = Alignment(horizontal='center', vertical='center')
    ws['M6'].font = Font(bold=True)
    ws['M6'].fill = blue_fill
    ws.merge_cells(start_row=6, start_column=14, end_row=9, end_column=14)
    ws['N6'] = "OBSERVACIONES"
    ws['N6'].alignment = Alignment(horizontal='center', vertical='center')
    ws['N6'].font = Font(bold=True)
    ws['N6'].fill = blue_fill
    ws.merge_cells(start_row=6, start_column=15, end_row=9, end_column=15)
    ws['O6'] = "¿CUMPLE LAS ESPECIFICACIONES?"
    ws['O6'].alignment = Alignment(horizontal='center', vertical='center', wrap_text=True)
    ws['O6'].font = Font(bold=True)
    ws['O6'].fill = blue_fill
    ws.merge_cells(start_row=6, start_column=16, end_row=9, end_column=16)
    ws['P6'] = "DILIGENCIADO POR"
    ws['P6'].alignment = Alignment(horizontal='center', vertical='center')
    ws['P6'].font = Font(bold=True)
    ws['P6'].fill = blue_fill
    ws.merge_cells(start_row=6, start_column=17, end_row=9, end_column=17)
    ws['Q6'] = "REVISADO POR"
    ws['Q6'].alignment = Alignment(horizontal='center', vertical='center')
    ws['Q6'].font = Font(bold=True)
    ws['Q6'].fill = blue_fill    

    # 5. Añadir los datos de resultados
    row_num = 10
    for resultado in resultados:
        ws.append([
            resultado.fecha_analisis.strftime("%d %b %Y") if resultado.fecha_analisis else '',
            resultado.lote,
            resultado.numero_registro,
            resultado.columna_codigo,
            resultado.tiempo_retencion,
            resultado.factor_capacidad,
            resultado.platos_teoricos,
            resultado.asimetria,
            resultado.resolucion,
            resultado.precision,
            resultado.señal_ruido,
            resultado.relacion_pico_valle,
            resultado.numero_secuencia,
            resultado.observaciones,
            'Sí' if resultado.cumple_especificaciones else 'No',
            resultado.diligenciado_por,
            resultado.revisado_por
        ])
        
        # Aplicar el estilo de ajuste de texto a cada celda en la fila de datos
        for cell in ws[row_num]:
            cell.alignment = Alignment(horizontal='center', vertical='center', wrap_text=True)
        row_num += 1

    # Aplicar bordes a todas las celdas con datos
    for row in ws.iter_rows():
        for cell in row:
            cell.border = thin_border
            cell.alignment = Alignment(horizontal='center', vertical='center', wrap_text=True)
    
    # Nuevo código para establecer un ancho de columna fijo
    # Esto asegura que la tabla se ajuste a la página de impresión
    for col_num in range(1, 18):
        col_letter = get_column_letter(col_num)
        ws.column_dimensions[col_letter].width = 12
    
    # 6. Preparar la respuesta HTTP
    response = HttpResponse(content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
    response['Content-Disposition'] = 'attachment; filename="informe_analisis.xlsx"'
    
    # Guardar el libro de trabajo en la respuesta
    wb.save(response)
    
    return response

#43. importamos la libreria panda.

#44. obtener el objeto de la especificación.

#45. obtener los resultados relacionados con esa especificación.

#46. crear un data frame de pandas a partir de los datos de Django.

#47. crear un archivo de excel en memoria.

#48. guardar el dataframe en el archivo de excel.
