from django.shortcuts import render #importa una función de django para renderizar (o mostrar) plantillas HTML.
def tabla_resultados(request):#define una función que recibe la solicitud del usuario.
    return render(request, 'tabla.html')#Django toma la solicitud y muestra el archivo HTML que esta en la carpeta templates.