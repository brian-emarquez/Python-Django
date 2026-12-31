from Templates_I.wsgi import * # importamos lo modulos de la carpeta wsgi.py
from core.erp.models import *

# LISTAR

for i in Category.objects.filter():
    print(i)