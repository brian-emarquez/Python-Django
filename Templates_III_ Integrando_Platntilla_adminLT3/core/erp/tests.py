from Templates_Integrando_Platntilla_adminLT3.wsgi import * # importamos lo modulos de la carpeta wsgi.py
from core.erp.models import *

# LISTAR

for i in Category.objects.filter():
    print(i)