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
import io #44
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, Border, Side, PatternFill
from openpyxl.utils import get_column_letter
from matplotlib import use
use('Agg')
from docx import Document #45
from matplotlib import pyplot as plt #46
from docx.shared import RGBColor #47
from docx.enum.text import WD_ALIGN_PARAGRAPH #48
import numpy as np #49 
from scipy import stats #50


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



#función para desacargar datos de excel.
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

    # Fila 6 y 9 (encabezados de la tabla de resultados)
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
    response['Content-Disposition'] = (f'attachment; filename="{especificacion.codigo_tecnica}_{especificacion.nombre_metodologia}_{especificacion.tipo_analisis}.xlsx"')
    
    # Guardar el libro de trabajo en la respuesta
    wb.save(response)
    
    return response

#43. importamos la libreria de pandas.

#44. se importa el modulo io sirve como portapapeles.






#DOCUMENTO WORD.
def descargar_word(request, id):
    #Obtener los datos del producto
    especificacion = get_object_or_404(Especificaciones, pk=id)
    
    #Obtener los datos de la base de datos y convertirlos a un DataFrame
    resultados = ResultadosUsuarios.objects.filter(especificacion=especificacion).order_by('fecha_analisis')
    df = pd.DataFrame(list(resultados.values()))

     #crear el documento de Word
    documento = Document()
    documento.add_heading(f'Informe de Estado validado para el producto {especificacion.nombre_metodologia} con codigo de validación {especificacion.codigo_validacion}',1)
    titulo = documento.paragraphs[-1]
    titulo.alignment = 1
    titulo.runs[0].font.color.rgb = RGBColor(0, 0, 0)

    documento.add_paragraph(''*2)

    # PREPARAR DATOS Y CREAR LA GRÁFICA (Tiempo de retención)
    
    if especificacion.tiempo_de_retencion and especificacion.tiempo_de_retencion.upper() !='N/A':
        #Agregar un parrafo de introducción
        documento.add_paragraph(f'Análisis de la tendencia del Tiempo de Retención para el producto {especificacion.nombre_metodologia}')
        parrafo = documento.paragraphs[-1]
        parrafo.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

        #Preparar los datos para la gráfica de tendencia.
        df['fecha_analisis'] = pd.to_datetime(df['fecha_analisis'])
    
        #Crear la gráfica de tiempo de retención.
        fig_tr, ax_tr = plt.subplots(figsize=(8, 5))
        ax_tr.plot(df['fecha_analisis'], df['tiempo_retencion'], marker='o', linestyle= '--', label='Tiempo de Retención')
        
        #Agregar las líneas de especificación
        #Dividir el string de rango y convertir a flotante
        try:
            rango = especificacion.tiempo_de_retencion.split('-')
            minimo_especificacion = float(rango[0].strip())
            maximo_especificacion = float(rango[1].strip())

            ax_tr.axhline(y=minimo_especificacion, color='red', linestyle='--', label='Minimo de Especificación')
            ax_tr.axhline(y=maximo_especificacion, color='red', linestyle='--', label='Máximo de Especificación')
        except (IndexError, ValueError):
            #Manejar el error si el formato del rango no es el esperado
            print("Error: El formato del rango de especificación no es válido (ej. '1.0 - 3.0').")

        ax_tr.set_title(f'Analisis de Tiempo de Retención {especificacion.nombre_metodologia}')
        ax_tr.set_xlabel('Fecha de Análisis')
        ax_tr.set_ylabel('Tiempo de Retención')
        ax_tr.grid(True)
        ax_tr.legend(loc='upper center',bbox_to_anchor=(0.5, -0.15))  # Muestra la leyenda con las etiquetas
        plt.subplots_adjust(bottom=0.25)
        
        #Guardar la gráfica en memoria como una imagen temporal
        buffer_tr = io.BytesIO()
        plt.savefig(buffer_tr, format='png')
        buffer_tr.seek(0)
        plt.close()

        if not df.empty:
             
            #Agregar tabla de resultados. tiempo de retención
            documento.add_heading('Tabla 1. Tiempo de Retención', level=1)
            titulo = documento.paragraphs[-1]
            titulo.alignment = 1
            titulo.runs[0].font.color.rgb = RGBColor(0, 0, 0)

            #Crear la tabla con el número de filas del DataFrame + 1 (para los encabezados)
            tabla = documento.add_table(rows=df.shape[0] + 2, cols=2)
            tabla.style = 'Table Grid'
    
            #Combinar las celdas de la primera fila para la especificación
            celda_especificacion = tabla.cell(0, 0)
            celda_especificacion_merge = tabla.cell(0, 1)
            celda_combinada = celda_especificacion.merge(celda_especificacion_merge)
    
    
            #Asignar el texto a la celda combinada
            celda_combinada.text = f"Especificación: {especificacion.tiempo_de_retencion} min"
            celda_combinada.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
            celda_combinada.paragraphs[0].runs[0].font.bold = True
    

            #Asignar los encabezados de la tabla
            hdr_cells = tabla.rows[1].cells
            hdr_cells[0].text = 'Lote'
            hdr_cells[0].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
            hdr_cells[0].paragraphs[0].runs[0].font.bold = True
            hdr_cells[1].text = 'Tiempo de Retención'
            hdr_cells[1].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
            hdr_cells[1].paragraphs[0].runs[0].font.bold = True
    
            #Llenar la tabla con los datos del DataFrame
            for i, fila in df.iterrows():
                row_cells = tabla.rows[i + 2].cells
                row_cells[0].text = str(fila['lote'])
                row_cells[1].text = str(fila['tiempo_retencion'])
                row_cells[1].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER

            #agregar un espacio en blanco.
            documento.add_paragraph(''*2)

            #insertar la grafica.
            documento.add_heading(f'Grafica. Tiempo de Retención {especificacion.nombre_metodologia}')
            titulo = documento.paragraphs[-1]
            titulo.alignment = 1
            titulo.runs[0].font.color.rgb = RGBColor(0, 0, 0)
            documento.add_picture(buffer_tr, width=documento.sections[0].page_width * 0.7)
            fechas_tr = [r.fecha_analisis for r in resultados]
            valores_tr = [r.tiempo_retencion for r in resultados]
            analisis_tr = analizar_parametro(
                fechas_tr, valores_tr,
                especificacion.tiempo_de_retencion,
                'Tiempo de Retención'
            )
            insertar_bloque_modelo(documento, analisis_tr, 'Tiempo de Retención')


    #PREPARAR DATOS Y CREAR GRAFICA (Factor de Capacidad).
    if 'factor_capacidad' in df.columns and especificacion.factor_de_capacidad and especificacion.factor_de_capacidad.upper() !='N/A':

        #Agregar un parrafo de introducción
        documento.add_paragraph(f'Análisis de la tendencia del Factor de capacidad para el producto {especificacion.nombre_metodologia}')
        parrafo = documento.paragraphs[-1]
        parrafo.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

        #Preparar los datos para la gráfica de tendencia.
        df['fecha_analisis'] = pd.to_datetime(df['fecha_analisis'])

        #Crear la gráfica de factor de capacidad.
        fig_fc, ax_fc = plt.subplots(figsize=(8, 5))
        ax_fc.plot(df['fecha_analisis'], df['factor_capacidad'], marker='o', linestyle='--', label='Factor de Capacidad')

        if '>=' in especificacion.factor_de_capacidad:
             minimo_especificacion_fc = float(especificacion.factor_de_capacidad.replace('>=', '').strip())
             ax_fc.axhline(y=minimo_especificacion_fc, color='red', linestyle='--', label='mayor igual a 2.0')

             ax_fc.set_title(f'Analisis de Factor de Capacidad {especificacion.nombre_metodologia}')
             ax_fc.set_xlabel('Fecha de Análisis')
             ax_fc.set_ylabel('Factor de capacidad')
             ax_fc.grid(True)
             ax_fc.legend(loc='upper center',bbox_to_anchor=(0.5, -0.15))  # Muestra la leyenda con las etiquetas
             plt.subplots_adjust(bottom=0.25)

             #Guardar la gráfica en memoria como una imagen temporal
             buffer_fc = io.BytesIO()
             plt.savefig(buffer_fc, format='png')
             buffer_fc.seek(0)
             plt.close()

             if not df.empty:
                    #Agregar tabla de resultados (Factor de capacidad)
                    documento.add_heading('Tabla 2. Factor de Capacidad', level=1)
                    titulo_fc = documento.paragraphs[-1]
                    titulo_fc.alignment = 1
                    titulo_fc.runs[0].font.color.rgb = RGBColor(0, 0, 0)

                    #Crear la tabla con el número de filas del DataFrame + 1 (para los encabezados)
                    tabla_fc = documento.add_table(rows=df.shape[0] + 2, cols=2)
                    tabla_fc.style = 'Table Grid'

                    #Combinar las celdas de la primera fila para la especificación
                    celda_especificacion_fc= tabla_fc.cell(0, 0)
                    celda_especificacion_merge_fc = tabla_fc.cell(0, 1)
                    celda_combinada_fc = celda_especificacion_fc.merge(celda_especificacion_merge_fc)

                    # Asignar el texto a la celda combinada
                    celda_combinada_fc.text = f"Especificación: {especificacion.factor_de_capacidad}"
                    celda_combinada_fc.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
                    celda_combinada_fc.paragraphs[0].runs[0].font.bold = True
                    
                    # Asignar los encabezados de la tabla
                    hdr_cells_fc = tabla_fc.rows[1].cells
                    hdr_cells_fc[0].text = 'Lote'
                    hdr_cells_fc[0].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
                    hdr_cells_fc[0].paragraphs[0].runs[0].font.bold = True
                    hdr_cells_fc[1].text = 'Factor de Capacidad'
                    hdr_cells_fc[1].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
                    hdr_cells_fc[1].paragraphs[0].runs[0].font.bold = True

                    # Llenar la tabla con los datos del DataFrame
                    for i, fila in df.iterrows():
                        row_cells_fc = tabla_fc.rows[i + 2].cells
                        row_cells_fc[0].text = str(fila['lote'])
                        row_cells_fc[1].text = str(fila['factor_capacidad'])
                        row_cells_fc[1].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER

                    #agregar un espacio en blanco.
                    documento.add_paragraph(''*2)

                    #insertar la grafica.
                    documento.add_heading(f'Grafica. Factor de Capacidad {especificacion.nombre_metodologia}')
                    titulo = documento.paragraphs[-1]
                    titulo.alignment = 1
                    titulo.runs[0].font.color.rgb = RGBColor(0, 0, 0)
                    documento.add_picture(buffer_fc, width=documento.sections[0].page_width * 0.7)
                    fechas_fc = [r.fecha_analisis for r in resultados]
                    valores_fc = [r.factor_capacidad for r in resultados]
                    analisis_fc = analizar_parametro(
                    fechas_fc, valores_fc,
                    especificacion.factor_de_capacidad,
                    'Factor de Capacidad'
                    )
                    insertar_bloque_modelo(documento, analisis_fc, 'Factor de Capacidad')

    #PREPARAR DATOS Y CREAR GRAFICA (Platos teoricos).
    if 'platos_teoricos' in df.columns and especificacion.platos_teoricos and especificacion.platos_teoricos.upper() !='N/A':

        #Agregar un parrafo de introducción
        documento.add_paragraph(f'Análisis de la tendencia de Platos Teoricos para el producto {especificacion.nombre_metodologia}')
        parrafo = documento.paragraphs[-1]
        parrafo.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

        #Preparar los datos para la gráfica de tendencia.
        df['fecha_analisis'] = pd.to_datetime(df['fecha_analisis'])

        #Crear la gráfica de platos teoricos.
        fig_pt, ax_pt = plt.subplots(figsize=(8, 5))
        ax_pt.plot(df['fecha_analisis'], df['platos_teoricos'], marker='o', linestyle='--', label='Platos Teoricos')

        if '>=' in especificacion.platos_teoricos:
            minimo_especificacion_pt = int(especificacion.platos_teoricos.replace('>=', '').strip())
            ax_pt.axhline(y=minimo_especificacion_pt, color='red', linestyle='--', label='mayor igual a 2.0')

            ax_pt.set_title(f'Analisis de Platos Teoricos {especificacion.nombre_metodologia}')
            ax_pt.set_xlabel('Fecha de Análisis')
            ax_pt.set_ylabel('Platos teoricos')
            ax_pt.grid(True)
            ax_pt.legend(loc='upper center',bbox_to_anchor=(0.5, -0.15))  # Muestra la leyenda con las etiquetas
            plt.subplots_adjust(bottom=0.25)

            #Guardar la gráfica en memoria como una imagen temporal
            buffer_pt = io.BytesIO()
            plt.savefig(buffer_pt, format='png')
            buffer_pt.seek(0)
            plt.close()

            if not df.empty:
                 #Agregar tabla de resultados (Platos Teoricos)
                 documento.add_heading('Tabla 3. Platos Teoricos', level=1)
                 titulo_pt = documento.paragraphs[-1]
                 titulo_pt.alignment = 1
                 titulo_pt.runs[0].font.color.rgb = RGBColor(0, 0, 0)

                 #Crear la tabla con el número de filas del DataFrame + 1 (para los encabezados)
                 tabla_pt = documento.add_table(rows=df.shape[0] + 2, cols=2)
                 tabla_pt.style = 'Table Grid'

                 #Combinar las celdas de la primera fila para la especificación
                 celda_especificacion_pt= tabla_pt.cell(0, 0)
                 celda_especificacion_merge_pt = tabla_pt.cell(0, 1)
                 celda_combinada_pt = celda_especificacion_pt.merge(celda_especificacion_merge_pt)

                 # Asignar el texto a la celda combinada
                 celda_combinada_pt.text = f"Especificación: {especificacion.platos_teoricos}"
                 celda_combinada_pt.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
                 celda_combinada_pt.paragraphs[0].runs[0].font.bold = True

                 # Asignar los encabezados de la tabla
                 hdr_cells_pt = tabla_pt.rows[1].cells
                 hdr_cells_pt[0].text = 'Lote'
                 hdr_cells_pt[0].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
                 hdr_cells_pt[0].paragraphs[0].runs[0].font.bold = True
                 hdr_cells_pt[1].text = 'Platos Teoricos'
                 hdr_cells_pt[1].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
                 hdr_cells_pt[1].paragraphs[0].runs[0].font.bold = True

                 # Llenar la tabla con los datos del DataFrame
                 for i, fila in df.iterrows():
                    row_cells_pt = tabla_pt.rows[i + 2].cells
                    row_cells_pt[0].text = str(fila['lote'])
                    row_cells_pt[1].text = str(fila['platos_teoricos'])
                    row_cells_pt[1].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER

                 #agregar un espacio en blanco.
                 documento.add_paragraph(''*2)

                 #insertar la grafica.
                 documento.add_heading(f'Grafica. Platos Teoricos {especificacion.nombre_metodologia}')
                 titulo = documento.paragraphs[-1]
                 titulo.alignment = 1
                 titulo.runs[0].font.color.rgb = RGBColor(0, 0, 0)
                 documento.add_picture(buffer_pt, width=documento.sections[0].page_width * 0.7)
                 fechas_pt = [r.fecha_analisis for r in resultados]
                 valores_pt = [r.platos_teoricos for r in resultados]
                 analisis_pt = analizar_parametro(
                 fechas_pt, valores_pt,
                 especificacion.platos_teoricos,
                 'Platos Teóricos'
                 )
                 insertar_bloque_modelo(documento, analisis_pt, 'Platos Teóricos')


    #PREPARAR DATOS Y CREAR GRAFICA (Asimetria)
    if 'asimetria' in df.columns and especificacion.asimetria and especificacion.asimetria.upper() !='N/A':

        documento.add_paragraph('')

        #Agregar un parrafo de introducción
        documento.add_paragraph(f'Análisis de la tendencia de Asimetria para el producto {especificacion.nombre_metodologia}')
        parrafo = documento.paragraphs[-1]
        parrafo.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

        #Preparar los datos para la gráfica de tendencia.
        df['fecha_analisis'] = pd.to_datetime(df['fecha_analisis'])

        #Crear la gráfica de asimetria.
        fig_as, ax_as = plt.subplots(figsize=(8, 5))
        ax_as.plot(df['fecha_analisis'], df['asimetria'], marker='o', linestyle='-', label='Asimetria')

        #Agregar las líneas de especificación
        #Dividir el string de rango y convertir a flotante
        try:
            rango = especificacion.asimetria.split('-')
            minimo_especificacion = float(rango[0].strip())
            maximo_especificacion = float(rango[1].strip())

            ax_as.axhline(y=minimo_especificacion, color='red', linestyle='--', label='Minimo de Especificación')
            ax_as.axhline(y=maximo_especificacion, color='red', linestyle='--', label='Máximo de Especificación')
        except (IndexError, ValueError):
            #Manejar el error si el formato del rango no es el esperado
            print("Error: El formato del rango de especificación no es válido (ej. '0.8 - 2.0').")

        ax_as.set_title(f'Analisis de Asimetria {especificacion.nombre_metodologia}')
        ax_as.set_xlabel('Fecha de Análisis')
        ax_as.set_ylabel('Asimetria')
        ax_as.grid(True)
        ax_as.legend(loc='upper center',bbox_to_anchor=(0.5, -0.15))  # Muestra la leyenda con las etiquetas
        plt.subplots_adjust(bottom=0.25)

        #Guardar la gráfica en memoria como una imagen temporal
        buffer_as = io.BytesIO()
        plt.savefig(buffer_as, format='png')
        buffer_as.seek(0)
        plt.close()

        if not df.empty:
                 #Agregar tabla de resultados (Asimetria)
                 documento.add_heading('Tabla 4. Asimetria', level=1)
                 titulo_as = documento.paragraphs[-1]
                 titulo_as.alignment = 1
                 titulo_as.runs[0].font.color.rgb = RGBColor(0, 0, 0)

                 #Crear la tabla con el número de filas del DataFrame + 1 (para los encabezados)
                 tabla_as = documento.add_table(rows=df.shape[0] + 2, cols=2)
                 tabla_as.style = 'Table Grid'

                 #Combinar las celdas de la primera fila para la especificación
                 celda_especificacion_as= tabla_as.cell(0, 0)
                 celda_especificacion_merge_as = tabla_as.cell(0, 1)
                 celda_combinada_as = celda_especificacion_as.merge(celda_especificacion_merge_as)

                 # Asignar el texto a la celda combinada
                 celda_combinada_as.text = f"Especificación: {especificacion.asimetria}"
                 celda_combinada_as.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
                 celda_combinada_as.paragraphs[0].runs[0].font.bold = True

                 # Asignar los encabezados de la tabla
                 hdr_cells_as = tabla_as.rows[1].cells
                 hdr_cells_as[0].text = 'Lote'
                 hdr_cells_as[0].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
                 hdr_cells_as[0].paragraphs[0].runs[0].font.bold = True
                 hdr_cells_as[1].text = 'Asimetria'
                 hdr_cells_as[1].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
                 hdr_cells_as[1].paragraphs[0].runs[0].font.bold = True

                 # Llenar la tabla con los datos del DataFrame
                 for i, fila in df.iterrows():
                    row_cells_as = tabla_as.rows[i + 2].cells
                    row_cells_as[0].text = str(fila['lote'])
                    row_cells_as[1].text = str(fila['asimetria'])
                    row_cells_as[1].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER

                 #agregar un espacio en blanco.
                 documento.add_paragraph(''*2)

                 #insertar la grafica.
                 documento.add_heading(f'Grafica. Asimetria {especificacion.nombre_metodologia}')
                 titulo = documento.paragraphs[-1]
                 titulo.alignment = 1
                 titulo.runs[0].font.color.rgb = RGBColor(0, 0, 0)
                 documento.add_picture(buffer_as, width=documento.sections[0].page_width * 0.7)
                 fechas_as = [r.fecha_analisis for r in resultados]
                 valores_as = [r.asimetria for r in resultados]
                 analisis_as = analizar_parametro(
                 fechas_as, valores_as,
                 especificacion.asimetria,
                 'Asimetría'
                 )
                 insertar_bloque_modelo(documento, analisis_as, 'Asimetría')


    #PREPARAR DATOS Y CREAR GRAFICA (Resolución).
    if 'resolucion' in df.columns and especificacion.resolucion and especificacion.resolucion.upper() !='N/A':

        documento.add_paragraph('')
         
        #Agregar un parrafo de introducción
        documento.add_paragraph(f'Análisis de la tendencia de Resolución para el producto {especificacion.nombre_metodologia}')
        parrafo = documento.paragraphs[-1]
        parrafo.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

        #Preparar los datos para la gráfica de tendencia.
        df['fecha_analisis'] = pd.to_datetime(df['fecha_analisis'])

        #Crear la gráfica de resolucion.
        fig_rs, ax_rs = plt.subplots(figsize=(8, 5))
        ax_rs.plot(df['fecha_analisis'], df['resolucion'], marker='o', linestyle='--', label='Resolución')

        if '>=' in especificacion.resolucion:
            minimo_especificacion_rs = float(especificacion.resolucion.replace('>=', '').strip())
            ax_rs.axhline(y=minimo_especificacion_rs, color='red', linestyle='--', label='mayor igual a 2.0')

            ax_rs.set_title(f'Analisis de Resolución {especificacion.nombre_metodologia}')
            ax_rs.set_xlabel('Fecha de Análisis')
            ax_rs.set_ylabel('Resolución')
            ax_rs.grid(True)
            ax_rs.legend(loc='upper center',bbox_to_anchor=(0.5, -0.15))  # Muestra la leyenda con las etiquetas
            plt.subplots_adjust(bottom=0.25)

            #Guardar la gráfica en memoria como una imagen temporal
            buffer_rs = io.BytesIO()
            plt.savefig(buffer_rs, format='png')
            buffer_rs.seek(0)
            plt.close()

            if not df.empty:
                 #Agregar tabla de resultados (Resolución)
                 documento.add_heading('Tabla 5. Resolución', level=1)
                 titulo_rs = documento.paragraphs[-1]
                 titulo_rs.alignment = 1
                 titulo_rs.runs[0].font.color.rgb = RGBColor(0, 0, 0)

                 #Crear la tabla con el número de filas del DataFrame + 1 (para los encabezados)
                 tabla_rs = documento.add_table(rows=df.shape[0] + 2, cols=2)
                 tabla_rs.style = 'Table Grid'

                 #Combinar las celdas de la primera fila para la especificación
                 celda_especificacion_rs= tabla_rs.cell(0, 0)
                 celda_especificacion_merge_rs = tabla_rs.cell(0, 1)
                 celda_combinada_rs = celda_especificacion_rs.merge(celda_especificacion_merge_rs)

                 # Asignar el texto a la celda combinada
                 celda_combinada_rs.text = f"Especificación: {especificacion.resolucion}"
                 celda_combinada_rs.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
                 celda_combinada_rs.paragraphs[0].runs[0].font.bold = True

                # Asignar los encabezados de la tabla
                 hdr_cells_rs = tabla_rs.rows[1].cells
                 hdr_cells_rs[0].text = 'Lote'
                 hdr_cells_rs[0].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
                 hdr_cells_rs[0].paragraphs[0].runs[0].font.bold = True
                 hdr_cells_rs[1].text = 'Resolución'
                 hdr_cells_rs[1].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
                 hdr_cells_rs[1].paragraphs[0].runs[0].font.bold = True

                 # Llenar la tabla con los datos del DataFrame
                 for i, fila in df.iterrows():
                    row_cells_rs = tabla_rs.rows[i + 2].cells
                    row_cells_rs[0].text = str(fila['lote'])
                    row_cells_rs[1].text = str(fila['resolucion'])
                    row_cells_rs[1].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER

                 #agregar un espacio en blanco.
                 documento.add_paragraph(''*2)

                 #insertar la grafica.
                 documento.add_heading(f'Grafica. Resolución {especificacion.nombre_metodologia}')
                 titulo = documento.paragraphs[-1]
                 titulo.alignment = 1
                 titulo.runs[0].font.color.rgb = RGBColor(0, 0, 0)
                 documento.add_picture(buffer_rs, width=documento.sections[0].page_width * 0.7)
                 fechas_rs = [r.fecha_analisis for r in resultados]
                 valores_rs = [r.resolucion for r in resultados]
                 analisis_rs = analizar_parametro(
                 fechas_rs, valores_rs,
                 especificacion.resolucion,
                 'Resolución'
                 )
                 insertar_bloque_modelo(documento, analisis_rs, 'Resolución')


    #PREPARAR DATOS Y CREAR GRAFICA (Precisión del sistema (RSD) STD 1)
    if 'precision' in df.columns and especificacion.precision_del_sistema and especificacion.precision_del_sistema.upper() !='N/A':
         
         documento.add_paragraph('')
         
         #Agregar un parrafo de introducción
         documento.add_paragraph(f'Análisis de la tendencia de precisión del sistema (RSD) para el producto {especificacion.nombre_metodologia}')
         parrafo = documento.paragraphs[-1]
         parrafo.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

         #Preparar los datos para la gráfica de tendencia.
         df['fecha_analisis'] = pd.to_datetime(df['fecha_analisis'])

         #Crear la gráfica de precisisón del sistema.
         fig_p, ax_p = plt.subplots(figsize=(8, 5))
         ax_p.plot(df['fecha_analisis'], df['precision'], marker='o', linestyle='--', label='Precisión del sistema (RSD) STD 1')

         if '<=' in especificacion.precision_del_sistema:
            maximo_especificacion_p = float(especificacion.precision_del_sistema.replace('<=', '').strip())
            ax_p.axhline(y=maximo_especificacion_p, color='red', linestyle='--', label='menor igual a 2.0')

            ax_p.set_title(f'Analisis de Precisión del Sistema {especificacion.nombre_metodologia}')
            ax_p.set_xlabel('Fecha de Análisis')
            ax_p.set_ylabel('Precisión del Sistema')
            ax_p.grid(True)
            ax_p.legend(loc='upper center',bbox_to_anchor=(0.5, -0.15))  # Muestra la leyenda con las etiquetas
            plt.subplots_adjust(bottom=0.25)

            #Guardar la gráfica en memoria como una imagen temporal
            buffer_p = io.BytesIO()
            plt.savefig(buffer_p, format='png')
            buffer_p.seek(0)
            plt.close()

            if not df.empty:
                 #Agregar tabla de resultados (Precisión del sistema)
                 documento.add_heading('Tabla 6. Precisión del Sistema (RSD)', level=1)
                 titulo_p = documento.paragraphs[-1]
                 titulo_p.alignment = 1
                 titulo_p.runs[0].font.color.rgb = RGBColor(0, 0, 0)

                 #Crear la tabla con el número de filas del DataFrame + 1 (para los encabezados)
                 tabla_p = documento.add_table(rows=df.shape[0] + 2, cols=2)
                 tabla_p.style = 'Table Grid'

                 #Combinar las celdas de la primera fila para la especificación
                 celda_especificacion_p= tabla_p.cell(0, 0)
                 celda_especificacion_merge_p = tabla_p.cell(0, 1)
                 celda_combinada_p = celda_especificacion_p.merge(celda_especificacion_merge_p)

                 # Asignar el texto a la celda combinada
                 celda_combinada_p.text = f"Especificación: {especificacion.precision_del_sistema}"
                 celda_combinada_p.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
                 celda_combinada_p.paragraphs[0].runs[0].font.bold = True

                 # Asignar los encabezados de la tabla
                 hdr_cells_p = tabla_p.rows[1].cells
                 hdr_cells_p[0].text = 'Lote'
                 hdr_cells_p[0].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
                 hdr_cells_p[0].paragraphs[0].runs[0].font.bold = True
                 hdr_cells_p[1].text = 'Precisión del Sistema (RSD) STD 1'
                 hdr_cells_p[1].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
                 hdr_cells_p[1].paragraphs[0].runs[0].font.bold = True

                 # Llenar la tabla con los datos del DataFrame
                 for i, fila in df.iterrows():
                    row_cells_p = tabla_p.rows[i + 2].cells
                    row_cells_p[0].text = str(fila['lote'])
                    row_cells_p[1].text = str(fila['precision'])
                    row_cells_p[1].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER

                 #agregar un espacio en blanco.
                 documento.add_paragraph(''*2)

                 #insertar la grafica.
                 documento.add_heading(f'Grafica. Precisión del Sistema (RSD) STD 1 {especificacion.nombre_metodologia}')
                 titulo = documento.paragraphs[-1]
                 titulo.alignment = 1
                 titulo.runs[0].font.color.rgb = RGBColor(0, 0, 0)
                 documento.add_picture(buffer_p, width=documento.sections[0].page_width * 0.7)
                 fechas_pr = [r.fecha_analisis for r in resultados]
                 valores_pr = [r.precision for r in resultados]
                 analisis_pr = analizar_parametro(
                 fechas_pr, valores_pr,
                 especificacion.precision_del_sistema,
                 'Precisión del sistema'
                 )
                 insertar_bloque_modelo(documento, analisis_pr, 'Precisión del sistema')

    #PREPARAR DATOS Y CREAR GRAFICA (SEÑAL RUIDO)
    if 'señal_ruido' in df.columns and especificacion.señal_ruido and especificacion.señal_ruido.upper() !='N/A':
         
         documento.add_paragraph('')
         
         #Agregar un parrafo de introducción
         documento.add_paragraph(f'Análisis de la tendencia de Señal Ruido para el producto {especificacion.nombre_metodologia}')
         parrafo = documento.paragraphs[-1]
         parrafo.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

         #Preparar los datos para la gráfica de tendencia.
         df['fecha_analisis'] = pd.to_datetime(df['fecha_analisis'])

         #Crear la gráfica de señal ruido.
         fig_sr, ax_sr = plt.subplots(figsize=(8, 5))
         ax_sr.plot(df['fecha_analisis'], df['señal_ruido'], marker='o', linestyle='--', label='Señal Ruido')

         if '>=' in especificacion.señal_ruido:
            minimo_especificacion_sr = float(especificacion.señal_ruido.replace('>=', '').strip())
            ax_sr.axhline(y=minimo_especificacion_sr, color='red', linestyle='--', label='Mayor igual')

            ax_sr.set_title(f'Analisis de Señal Ruido {especificacion.nombre_metodologia}')
            ax_sr.set_xlabel('Fecha de Análisis')
            ax_sr.set_ylabel('Señal Ruido')
            ax_sr.grid(True)
            ax_sr.legend(loc='upper center',bbox_to_anchor=(0.5, -0.15))  # Muestra la leyenda con las etiquetas
            plt.subplots_adjust(bottom=0.25)

            #Guardar la gráfica en memoria como una imagen temporal
            buffer_sr = io.BytesIO()
            plt.savefig(buffer_sr, format='png')
            buffer_sr.seek(0)
            plt.close()

            if not df.empty:
                 #Agregar tabla de resultados (señal ruido)
                 documento.add_heading('Tabla 7. señal ruido', level=1)
                 titulo_sr = documento.paragraphs[-1]
                 titulo_sr.alignment = 1
                 titulo_sr.runs[0].font.color.rgb = RGBColor(0, 0, 0)

                 #Crear la tabla con el número de filas del DataFrame + 1 (para los encabezados)
                 tabla_sr = documento.add_table(rows=df.shape[0] + 2, cols=2)
                 tabla_sr.style = 'Table Grid'

                 #Combinar las celdas de la primera fila para la especificación
                 celda_especificacion_sr= tabla_sr.cell(0, 0)
                 celda_especificacion_merge_sr = tabla_sr.cell(0, 1)
                 celda_combinada_sr = celda_especificacion_sr.merge(celda_especificacion_merge_sr)

                 # Asignar el texto a la celda combinada
                 celda_combinada_sr.text = f"Especificación: {especificacion.señal_ruido}"
                 celda_combinada_sr.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
                 celda_combinada_sr.paragraphs[0].runs[0].font.bold = True

                 # Asignar los encabezados de la tabla
                 hdr_cells_sr = tabla_sr.rows[1].cells
                 hdr_cells_sr[0].text = 'Lote'
                 hdr_cells_sr[0].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
                 hdr_cells_sr[0].paragraphs[0].runs[0].font.bold = True
                 hdr_cells_sr[1].text = 'Señal Ruido'
                 hdr_cells_sr[1].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
                 hdr_cells_sr[1].paragraphs[0].runs[0].font.bold = True

                 # Llenar la tabla con los datos del DataFrame
                 for i, fila in df.iterrows():
                    row_cells_sr = tabla_sr.rows[i + 2].cells
                    row_cells_sr[0].text = str(fila['lote'])
                    row_cells_sr[1].text = str(fila['señal_ruido'])
                    row_cells_sr[1].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER

                 #agregar un espacio en blanco.
                 documento.add_paragraph(''*2)

                 #insertar la grafica.
                 documento.add_heading(f'Grafica. Señal Ruido {especificacion.nombre_metodologia}')
                 titulo = documento.paragraphs[-1]
                 titulo.alignment = 1
                 titulo.runs[0].font.color.rgb = RGBColor(0, 0, 0)
                 documento.add_picture(buffer_sr, width=documento.sections[0].page_width * 0.7)
                 fechas_sr = [r.fecha_analisis for r in resultados]
                 valores_sr = [r.señal_ruido for r in resultados]
                 analisis_sr = analizar_parametro(
                 fechas_sr, valores_sr,
                 especificacion.señal_ruido,
                 'Señal Ruido'
                 )
                 insertar_bloque_modelo(documento, analisis_sr, 'Señal Ruido')

    

    #PREPARAR DATOS Y CREAR GRAFICA (Relación pico valle)
    if 'relacion_pico_valle' in df.columns and especificacion.relacion_pico_valle and especificacion.relacion_pico_valle.upper() !='N/A':
                  
         #Agregar un parrafo de introducción
         documento.add_paragraph(f'Análisis de la tendencia de Relación Pico Valle para el producto {especificacion.nombre_metodologia}')
         parrafo = documento.paragraphs[-1]
         parrafo.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

         #Preparar los datos para la gráfica de tendencia.
         df['fecha_analisis'] = pd.to_datetime(df['fecha_analisis'])

         #Crear la gráfica de señal ruido.
         fig_pv, ax_pv = plt.subplots(figsize=(8, 5))
         ax_pv.plot(df['fecha_analisis'], df['relacion_pico_valle'], marker='o', linestyle='--', label='Relación Pico Valle')

         if '>=' in especificacion.relacion_pico_valle:
              minimo_especificacion_pv = float(especificacion.relacion_pico_valle.replace('>=', '').strip())
              ax_pv.axhline(y=minimo_especificacion_pv, color='red', linestyle='--', label='Mayor igual')

              ax_pv.set_title(f'Analisis de Relación Pico Valle {especificacion.nombre_metodologia}')
              ax_pv.set_xlabel('Fecha de Análisis')
              ax_pv.set_ylabel('Relación Pico Valle')
              ax_pv.grid(True)
              ax_pv.legend(loc='upper center',bbox_to_anchor=(0.5, -0.15))  # Muestra la leyenda con las etiquetas
              plt.subplots_adjust(bottom=0.25)

              #Guardar la gráfica en memoria como una imagen temporal
              buffer_pv = io.BytesIO()
              plt.savefig(buffer_pv, format='png')
              buffer_pv.seek(0)
              plt.close()

              if not df.empty:
                 #Agregar tabla de resultados (relación pico valle)
                 documento.add_heading('Tabla 8. Relación Pico Valle', level=1)
                 titulo_pv = documento.paragraphs[-1]
                 titulo_pv.alignment = 1
                 titulo_pv.runs[0].font.color.rgb = RGBColor(0, 0, 0)

                 #Crear la tabla con el número de filas del DataFrame + 1 (para los encabezados)
                 tabla_pv = documento.add_table(rows=df.shape[0] + 2, cols=2)
                 tabla_pv.style = 'Table Grid'

                 #Combinar las celdas de la primera fila para la especificación
                 celda_especificacion_pv= tabla_pv.cell(0, 0)
                 celda_especificacion_merge_pv = tabla_pv.cell(0, 1)
                 celda_combinada_pv = celda_especificacion_pv.merge(celda_especificacion_merge_pv)

                 # Asignar el texto a la celda combinada
                 celda_combinada_pv.text = f"Especificación: {especificacion.relacion_pico_valle}"
                 celda_combinada_pv.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
                 celda_combinada_pv.paragraphs[0].runs[0].font.bold = True

                 # Asignar los encabezados de la tabla
                 hdr_cells_pv = tabla_pv.rows[1].cells
                 hdr_cells_pv[0].text = 'Lote'
                 hdr_cells_pv[0].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
                 hdr_cells_pv[0].paragraphs[0].runs[0].font.bold = True
                 hdr_cells_pv[1].text = 'Relación Pico Valle'
                 hdr_cells_pv[1].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
                 hdr_cells_pv[1].paragraphs[0].runs[0].font.bold = True

                 # Llenar la tabla con los datos del DataFrame
                 for i, fila in df.iterrows():
                    row_cells_pv = tabla_pv.rows[i + 2].cells
                    row_cells_pv[0].text = str(fila['lote'])
                    row_cells_pv[1].text = str(fila['relacion_pico_valle'])
                    row_cells_pv[1].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER

                 #agregar un espacio en blanco.
                 documento.add_paragraph('')

                 #insertar la grafica.
                 documento.add_heading(f'Grafica. Relacion Pico Valle {especificacion.nombre_metodologia}')
                 titulo = documento.paragraphs[-1]
                 titulo.alignment = 1
                 titulo.runs[0].font.color.rgb = RGBColor(0, 0, 0)
                 documento.add_picture(buffer_pv, width=documento.sections[0].page_width * 0.7)
                 fechas_pv = [r.fecha_analisis for r in resultados]
                 valores_pv = [r.relacion_pico_valle for r in resultados]
                 analisis_pv = analizar_parametro(
                 fechas_pv, valores_pv,
                 especificacion.relacion_pico_valle,
                 'Relación Pico valle'
                 )
                 insertar_bloque_modelo(documento, analisis_pv, 'Relación Pico Valle')

    #Guardar el documento en un buffer para la descarga
    doc_buffer = io.BytesIO()
    documento.save(doc_buffer)
    doc_buffer.seek(0)

    # PREPARAR LA RESPUESTA PARA LA DESCARGA
    
    #Preparar una respuesta HTTP vacía por ahora
    response = HttpResponse(doc_buffer.getvalue(), content_type='application/vnd.openxmlformats-officedocument.wordprocessingml.document')
    

    response['Content-Disposition'] = f'attachment; filename="{especificacion.codigo_tecnica}_{especificacion.nombre_metodologia}_{especificacion.tipo_analisis}.docx"'
    
    #Devolver el archivo Word para su descarga
    return response


#45. importamos las bibliotecas para word.

#46. importamos las bibliotecas para graficas.

#47. importamos el estilo de word para color de texto.

#48. importamos el estilo de centrar texto 

#49. importamos libreria de numpy analisis de datos

#50. importamos scipy para modelo de ajuste de datos

# ============================================================
# FUNCIONES AUXILIARES PARA EL MODELO DE AJUSTE DE DATOS
# ============================================================


# funcion para convertir fechas a dias
def convertir_fechas_a_dias(fechas):
    """ Convierte una lista de fechas a dias transcurridos desde la primera."""
    fechas_ordenadas = sorted(fechas)
    fecha_inicio = fechas_ordenadas[0]
    return [(f - fecha_inicio).days for f in fechas]

# función para comvertir valores en rangos (especificaciones)
def transformar_limite(texto):
    """
    Convierte el texto de especificacion en (tipo, min, max).
    Ejemplos:
      '2.0 - 4.5'   -> ('rango', 2.0, 4.5)
      '>= 2000'     -> ('min', 2000.0, None)
      '<= 2.0'      -> ('max', None, 2.0)
    Devuelve (None, None, None) si no se puede trasnformar.
    """
    if not texto:
        return (None, None, None)
    t = str(texto).strip().upper()
    if t == 'N/A':
        return (None, None, None)
    try:
        if '>=' in t:
            return ('min', float(t.replace('>=', '').strip()), None)
        if '<=' in t:
            return ('max', None, float(t.replace('<=', '').strip()))
        if '-' in t:
            partes = t.split('-')
            return ('rango', float(partes[0].strip()), float(partes[1].strip()))
    except (ValueError, IndexError):
        pass
    return (None, None, None)


# fución del modelo de ajuste lineal
def ajustar_lineal(x, y):
    """Regresion lineal simple. Devuelve dict con coef, R2, RMSE (Raiz del error cuadratico medio), MAPE (Error porcentual absoluto medio) pendiente."""
    x = np.array(x, dtype=float)
    y = np.array(y, dtype=float)
    pendiente, intercepto, r, _ , _ = stats.linregress(x, y)
    y_pred = intercepto + pendiente * x
    residuos = y - y_pred
    ss_res = np.sum(residuos ** 2)
    ss_tot = np.sum((y - np.mean(y)) ** 2)
    r2 = 1 - (ss_res / ss_tot) if ss_tot > 0 else 0
    rmse = float(np.sqrt(np.mean(residuos ** 2)))
    y_abs = np.where(y == 0, 1e-10, y)
    mape = float(np.mean(np.abs(residuos / y_abs)) * 100)
    return {
        'tipo': 'lineal',
        'pendiente': float(pendiente),
        'intercepto': float(intercepto),
        'r2': float(r2),
        'rmse': rmse,
        'mape': mape,
        'y_pred': y_pred,
        'residuos': residuos,
    }

# Encontrar el limite si el parmetro sale de especificación.
def calcular_dias_hasta_limite(modelo, limite, direccion):
    """
    Estima en cuantos dias el modelo toca el limite.
    limite: valor numerico del limite (min o max segun direccion)
    direccion: 'sube' o 'baja'
    Devuelve dias (float) o None si no lo toca.
    """
    pendiente = modelo['pendiente']
    intercepto = modelo['intercepto']
    if pendiente == 0:
        return None
    # y = intercepto + pendiente * x  ->  x = (limite - intercepto) / pendiente
    x_limite = (limite - intercepto) / pendiente
    if x_limite < 0:
        return None
    # Solo tiene sentido si va en la direccion del limite
    if direccion == 'sube' and pendiente <= 0:
        return None
    if direccion == 'baja' and pendiente >= 0:
        return None
    return float(x_limite)

# Determinar veredicto en el analisis de los parametros
def determinar_veredicto(modelo, lim_min, lim_max, valores_reales):
    # Fuera de especificacion
    for v in valores_reales:
        if lim_min is not None and v < lim_min:
            return ('FUERA DE ESPECIFICACION', None)
        if lim_max is not None and v > lim_max:
            return ('FUERA DE ESPECIFICACION', None)

    r2 = modelo['r2']
    pendiente = modelo['pendiente']

    if r2 < 0.50:
        return ('INESTABLE', None)

    if pendiente != 0:
        if pendiente > 0 and lim_max is not None:
            dias = calcular_dias_hasta_limite(modelo, lim_max, 'sube')
            if dias is not None and dias < 365:
                return ('DERIVA', dias)
            elif dias is not None:
                return ('ESTABLE CON TENDENCIA LEVE', dias)
        elif pendiente < 0 and lim_min is not None:
            dias = calcular_dias_hasta_limite(modelo, lim_min, 'baja')
            if dias is not None and dias < 365:
                return ('DERIVA', dias)
            elif dias is not None:
                return ('ESTABLE CON TENDENCIA LEVE', dias)
        else:
            return ('DERIVA SIN LIMITE DEFINIDO', None)

    return ('ESTABLE', None)

# texto automaticos depenediendo de los resultados
def generar_texto_interpretacion(parametro_legible, modelo, veredicto, dias, r2, rmse, mape):
    """Genera el parrafo automatico de interpretacion."""
    base = f"El parametro {parametro_legible} presenta un R² = {r2:.4f}, un RMSE de {rmse:.4f} y un MAPE de {mape:.2f} %. "
    if veredicto == 'ESTABLE':
        return base + "No se observa tendencia evidente (apreciable); el parametro se mantiene estable dentro de especificacion."
    if veredicto == 'ESTABLE CON TENDENCIA LEVE':
        return base + f"Se observa una tendencia leve pero el modelo no alcanzaria el limite de especificacion en el corto plazo ({dias:.0f} dias estimados)."
    if veredicto == 'DERIVA':
        return base + f"Se detecta deriva sostenida: al ritmo actual, el parametro alcanzaria el limite de especificacion en aproximadamente {dias:.0f} dias. Se recomienda seguimiento."
    if veredicto == 'INESTABLE':
        return base + "El modelo no logra explicar adecuadamente la variabilidad (R² < 0.50); el parametro es inestable y no permite prediccion confiable."
    if veredicto == 'FUERA DE ESPECIFICACION':
        return base + "Se identificaron valores fuera del limite de especificacion. Requiere accion correctiva inmediata."
    return base


# analisis de parametros con las funciones auxiliares
def analizar_parametro(fechas, valores, texto_especificacion, parametro_legible):
    """
    Funcion principal. Recibe listas alineadas de fechas y valores.
    Devuelve un dict con todo el analisis, o None si no se puede analizar.
    """
    # Filtrar N/A y None
    datos = [(f, v) for f, v in zip(fechas, valores) if v not in (None, '', 'N/A')]
    if len(datos) < 3:
        return {'suficiente': False, 'motivo': 'Menos de 3 datos validos', 'parametro': parametro_legible}

    fechas_ok = [d[0] for d in datos]
    valores_ok = [float(d[1]) for d in datos]
    x = convertir_fechas_a_dias(fechas_ok)
    y = valores_ok

    tipo_limite, lim_min, lim_max = transformar_limite(texto_especificacion)

    modelo = ajustar_lineal(x, y)

    veredicto, dias = determinar_veredicto(modelo, lim_min, lim_max, valores_ok)
    texto = generar_texto_interpretacion(parametro_legible, modelo, veredicto, dias or 0, modelo['r2'], modelo['rmse'], modelo['mape'])

    return {
        'suficiente': True,
        'parametro': parametro_legible,
        'modelo': modelo,
        'veredicto': veredicto,
        'dias_hasta_limite': dias,
        'texto': texto,
        'x': x,
        'y': y,
        'tipo_limite': tipo_limite,
        'lim_min': lim_min,
        'lim_max': lim_max,
    }


# función graficas con nuevos modelos.
def crear_grafica_con_modelo(analisis, titulo, ylabel):
    """
    Genera figura con: puntos reales, modelo ajustado,
    limites de especificacion y proyeccion.
    """
    x = np.array(analisis['x'], dtype=float)
    y = np.array(analisis['y'], dtype=float)
    modelo = analisis['modelo']
    lim_min = analisis['lim_min']
    lim_max = analisis['lim_max']

    fig, ax = plt.subplots(figsize=(8, 7))
    ax.scatter(x, y, color='steelblue', s=55, zorder=3, label='Datos reales')

    # Extender el eje X 60 dias para ver la proyeccion
    x_suave = np.linspace(x.min(), x.max() + 60, 200)

    y_suave = modelo['intercepto'] + modelo['pendiente'] * x_suave
    ax.plot(x_suave, y_suave, color='darkorange', linewidth=2,
            label='Modelo lineal ajustado', zorder=2)
    
    if lim_min is not None:
        ax.axhline(y=lim_min, color='red', linestyle='--', label='Limite inferior')
    if lim_max is not None:
        ax.axhline(y=lim_max, color='red', linestyle='--', label='Limite superior')

    ax.set_title(titulo)
    ax.set_xlabel('Dias desde el primer analisis')
    ax.set_ylabel(ylabel)
    ax.grid(True, alpha=0.3)
    ax.legend(loc='upper center', bbox_to_anchor=(0.5, -0.18), ncol=2, fontsize=8)
    plt.tight_layout()
    plt.subplots_adjust(bottom=0.28)

    buffer = io.BytesIO()
    plt.savefig(buffer, format='png', dpi=110)
    buffer.seek(0)
    plt.close()
    return buffer


# Lo metemos en el word.
def insertar_bloque_modelo(documento, analisis, ylabel):
    """Inserta tabla resumen, proyeccion, texto y grafica del modelo."""
    if not analisis.get('suficiente'):
        documento.add_paragraph(
            f"Modelo no aplicable: {analisis.get('motivo', 'datos insuficientes')}.")
        return

    modelo = analisis['modelo']
    veredicto = analisis['veredicto']

    documento.add_heading(f'Modelo de ajuste — {analisis["parametro"]}', level=2)
    documento.paragraphs[-1].alignment = 1
    documento.paragraphs[-1].runs[0].font.color.rgb = RGBColor(0, 0, 0)

    # Tabla resumen 2x6
    tabla_m = documento.add_table(rows=2, cols=6)
    tabla_m.style = 'Table Grid'
    encabezados = ['Modelo', 'Ecuacion', 'R²', 'RMSE', 'MAPE', 'Veredicto']
    if modelo['pendiente'] >= 0:
        ecuacion = f"y = {modelo['intercepto']:.3f} + {modelo['pendiente']:.5f}·x"
    else:
        ecuacion = f"y = {modelo['intercepto']:.3f} - {abs(modelo['pendiente']):.5f}·x"
    valores_fila = [
        modelo['tipo'].capitalize(),
        ecuacion,
        f"{modelo['r2']:.3f}",
        f"{modelo['rmse']:.4f}",
        f"{modelo['mape']:.2f}",
        f"{veredicto}",
    ]
    for j, h in enumerate(encabezados):
        c = tabla_m.rows[0].cells[j]
        c.text = h
        c.paragraphs[0].runs[0].font.bold = True
        c.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
    for j, v in enumerate(valores_fila):
        c = tabla_m.rows[1].cells[j]
        c.text = str(v)
        c.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER

    documento.add_paragraph('') 

    if analisis['dias_hasta_limite'] is not None:
        p = documento.add_paragraph()
        run = p.add_run(
            f"Proyeccion: el parametro alcanzaria el limite de especificacion "
            f"en aproximadamente {analisis['dias_hasta_limite']:.0f} dias.")
        run.italic = True
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    documento.add_paragraph(analisis['texto'])
    documento.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    documento.add_heading(
        f'Grafica. {analisis["parametro"]} con modelo ajustado', level=1)
    documento.paragraphs[-1].alignment = 1
    documento.paragraphs[-1].runs[0].font.color.rgb = RGBColor(0, 0, 0)
    buffer_graf = crear_grafica_con_modelo(analisis, analisis['parametro'], ylabel)
    documento.add_picture(buffer_graf, width=documento.sections[0].page_width * 0.75)
    documento.add_paragraph('')