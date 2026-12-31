# PARAMETRO EN URL
# Envio de 2 variables 

from django.http import HttpResponse
import datetime


# Contenido Dinamico
def saludo (request):
    documento = """
    <html>
    <body>
    <h1>
    Hola github esta es nuestra primera pagina con Djangoo
    </h1>
    </body>
    </html>
    """

    return HttpResponse(documento)

def despedida (request):
    return HttpResponse("Hasta luego Github")


# Funcion que muestra la fecha Actual
def dameFecha(request):

    fecha_actual=datetime.datetime.now()

    documento = """
    <html>
    <body>
    <h2>

    Fecha y Hora Actuales: %s

    </h2>
    </body>
    </html>""" % fecha_actual

    return HttpResponse(documento)

# Funcion que calcula la edad en fecha indeterminadas
def calculaEdad(request, agno, edad):
    
    #edadActual=18 

    periodo = agno-2020
    edadFutura = edad+periodo
    documento="<html><body><h2>En el año %s tendras %s años" %(agno, edadFutura)

    return HttpResponse(documento)





