<h2 align="center"> Framework | Learn Django - Rest framework </h2>
<h4 align="center"> The web framework for perfectionists with deadlines </h4>

<p align="center">
  <img src="https://img.shields.io/github/languages/top/brian-emarquez/Python-Django?color=red" alt="Lenguaje principal">
  <a href="https://github.com/brian-emarquez/Python-Django/stargazers"><img src="https://img.shields.io/github/stars/brian-emarquez/Python-Django.svg?style=flat" alt="Stars"></a>
  <a href="https://github.com/brian-emarquez/Python-Django/network"><img src="https://img.shields.io/github/forks/brian-emarquez/Python-Django.svg?style=flat" alt="Forks"></a>
  <img src="https://img.shields.io/github/languages/code-size/brian-emarquez/Python-Django" alt="Tamaño del código">
  <a href="./LICENCE"><img src="https://img.shields.io/badge/License-MIT-green" alt="Licencia MIT"></a>
  <img src="https://img.shields.io/badge/Platform-Windows-blue" alt="Windows">
  <img src="https://img.shields.io/badge/Platform-Linux-red" alt="Linux">
  <br>
  <img src="https://img.shields.io/github/last-commit/brian-emarquez/Python-Django?color=yellow&style=for-the-badge" alt="Último commit">
  <img src="https://img.shields.io/github/languages/count/brian-emarquez/Python-Django?style=for-the-badge" alt="Cantidad de lenguajes">
</p>

<table align="center">
  <tr>
    <td align="center" style="padding:0;width:50%;">
      <img align="center" style="padding:0;" src="./Images/sider.gif" />
    </td>
  </tr>
</table>

Django is a high-level Python web framework that encourages rapid development and clean, pragmatic design. Thanks for checking it out. - [Django Github](https://github.com/django/django)

_Instalar Django_

[www.djangoproject.com](https://www.djangoproject.com/download/)


## Como ejecutar un proyecto

Cada carpeta es un proyecto independiente. Entra en la carpeta que contiene `manage.py` y ejecuta:

```bash
python -m venv env
env\Scripts\activate          # Windows
source env/bin/activate        # Linux
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

- El archivo de dependencias puede llamarse `requirements.txt`, `requeriments.txt` o `requerimientos.txt`, o estar dentro de la carpeta `requirements/`. Si el proyecto no lo incluye, instala Django con `pip install Django`.
- Las versiones fijadas son de 2020 a 2023: usa la version de Python que corresponda a cada version de Django (por ejemplo, Python 3.8 para Django 3.x).
- Varios proyectos necesitan PostgreSQL, MariaDB o Redis en ejecucion. Revisa `DATABASES` en `settings.py` o el archivo `.env`.
- Si el proyecto trae un archivo `.env.example`, copialo como `.env` en la misma carpeta y pon tus propios valores antes de ejecutarlo. El archivo `.env` no se sube a Git.
- `API_Forms` lee el correo de las variables de entorno `EMAIL_HOST_USER` y `EMAIL_HOST_PASSWORD`.

## Tabla de Contenidos

| Numeration   | Check  |    Topic      |   Quantization   |    Edit Gitpod    |    Downloads    |  link  |
| ------------ |--------|-------------- |----------------- |------------------ |---------------- |-------- |
| 001 | :heavy_check_mark: | [Instalador ](#instalador) | <img src="https://media.giphy.com/media/QyyxtvcuD2Zn71yBis/giphy.gif" width="25px"> | <img src="https://media.giphy.com/media/n5D9zrPhi98Z59tsdH/giphy.gif" width="25px"> | 💾 | [ ⬅️ Atras](https://github.com/brian-emarquez) |
| 002 | :heavy_check_mark: | [Modelo Vista Controlador  ](#modelo-vista-controlador) | <img src="https://media.giphy.com/media/QyyxtvcuD2Zn71yBis/giphy.gif" width="25px"> | <img src="https://media.giphy.com/media/n5D9zrPhi98Z59tsdH/giphy.gif" width="25px"> | 💾 | [ ⬅️ Atras](https://github.com/brian-emarquez) |
| 003 | :heavy_check_mark: | [Características ](#características) | <img src="https://media.giphy.com/media/QyyxtvcuD2Zn71yBis/giphy.gif" width="25px"> | <img src="https://media.giphy.com/media/n5D9zrPhi98Z59tsdH/giphy.gif" width="25px"> | 💾 | [ ⬅️ Atras](https://github.com/brian-emarquez) |
| 004 | :heavy_check_mark: | [Principales Comandos ](#principales-comandos) | <img src="https://media.giphy.com/media/QyyxtvcuD2Zn71yBis/giphy.gif" width="25px"> | <img src="https://media.giphy.com/media/n5D9zrPhi98Z59tsdH/giphy.gif" width="25px"> | 💾 | [ ⬅️ Atras](https://github.com/brian-emarquez) |
| 005 | :heavy_check_mark: | [Base de datos](#base-de-datos) | <img src="https://media.giphy.com/media/QyyxtvcuD2Zn71yBis/giphy.gif" width="25px"> | <img src="https://media.giphy.com/media/n5D9zrPhi98Z59tsdH/giphy.gif" width="25px"> | 💾 | [ ⬅️ Atras](https://github.com/brian-emarquez) |
| 006 | :heavy_check_mark: | [Manejo de datos por Consola ](#manejo-de-datos-por-consola) | <img src="https://media.giphy.com/media/QyyxtvcuD2Zn71yBis/giphy.gif" width="25px"> | <img src="https://media.giphy.com/media/n5D9zrPhi98Z59tsdH/giphy.gif" width="25px"> | 💾 | [ ⬅️ Atras](https://github.com/brian-emarquez) |
| 007 | :heavy_check_mark: | [Arquitectura](#arquitectura) | <img src="https://media.giphy.com/media/QyyxtvcuD2Zn71yBis/giphy.gif" width="25px"> | <img src="https://media.giphy.com/media/n5D9zrPhi98Z59tsdH/giphy.gif" width="25px"> | 💾 | [ ⬅️ Atras](https://github.com/brian-emarquez) |
| 008 | :heavy_check_mark: | [Jerarquia u orden de llamadas desde plantilla](#jerarquia-u-orden-de-llamadas-desde-plantilla) | <img src="https://media.giphy.com/media/QyyxtvcuD2Zn71yBis/giphy.gif" width="25px"> | <img src="https://media.giphy.com/media/n5D9zrPhi98Z59tsdH/giphy.gif" width="25px"> | 💾 | [ ⬅️ Atras](https://github.com/brian-emarquez) |
| 009 | :heavy_check_mark: | [API Forms ](#api-form) | <img src="https://media.giphy.com/media/QyyxtvcuD2Zn71yBis/giphy.gif" width="25px"> | <img src="https://media.giphy.com/media/n5D9zrPhi98Z59tsdH/giphy.gif" width="25px"> | 💾 | [ ⬅️ Atras](https://github.com/brian-emarquez) |
| 010 | :heavy_check_mark: | [Proyecto vs Aplicacion ](#proyecto-vs-aplicacion) | <img src="https://media.giphy.com/media/QyyxtvcuD2Zn71yBis/giphy.gif" width="25px"> | <img src="https://media.giphy.com/media/n5D9zrPhi98Z59tsdH/giphy.gif" width="25px"> | 💾 | [ ⬅️ Atras](https://github.com/brian-emarquez) |
| 011 | :heavy_check_mark: | [Pycharm ](#pycharm) | <img src="https://media.giphy.com/media/QyyxtvcuD2Zn71yBis/giphy.gif" width="25px"> | <img src="https://media.giphy.com/media/n5D9zrPhi98Z59tsdH/giphy.gif" width="25px"> | 💾 | [ ⬅️ Atras](https://github.com/brian-emarquez) |
| 012 | :heavy_check_mark: | [Envio de Email ](#envio-de-email) | <img src="https://media.giphy.com/media/QyyxtvcuD2Zn71yBis/giphy.gif" width="25px"> | <img src="https://media.giphy.com/media/n5D9zrPhi98Z59tsdH/giphy.gif" width="25px"> | 💾 | [ ⬅️ Atras](https://github.com/brian-emarquez) |
| 013 | :heavy_check_mark: | [Models ](#models) | <img src="https://media.giphy.com/media/QyyxtvcuD2Zn71yBis/giphy.gif" width="25px"> | <img src="https://media.giphy.com/media/n5D9zrPhi98Z59tsdH/giphy.gif" width="25px"> | 💾 | [ ⬅️ Atras](https://github.com/brian-emarquez) |
| 014 | :heavy_check_mark: | [ORM ](#orm) | <img src="https://media.giphy.com/media/QyyxtvcuD2Zn71yBis/giphy.gif" width="25px"> | <img src="https://media.giphy.com/media/n5D9zrPhi98Z59tsdH/giphy.gif" width="25px"> | 💾 | [ ⬅️ Atras](https://github.com/brian-emarquez) |
| 015 | :heavy_check_mark: | [Archivos estaticos](#archivos-estaticos) | <img src="https://media.giphy.com/media/QyyxtvcuD2Zn71yBis/giphy.gif" width="25px"> | <img src="https://media.giphy.com/media/n5D9zrPhi98Z59tsdH/giphy.gif" width="25px"> | 💾 | [ ⬅️ Atras](https://github.com/brian-emarquez) |
| 016 | :heavy_check_mark: | [Views](#views) | <img src="https://media.giphy.com/media/QyyxtvcuD2Zn71yBis/giphy.gif" width="25px"> | <img src="https://media.giphy.com/media/n5D9zrPhi98Z59tsdH/giphy.gif" width="25px"> | 💾 | [ ⬅️ Atras](https://github.com/brian-emarquez) |
| 017 | :heavy_check_mark: | [Parametros](#parametros) | <img src="https://media.giphy.com/media/QyyxtvcuD2Zn71yBis/giphy.gif" width="25px"> | <img src="https://media.giphy.com/media/n5D9zrPhi98Z59tsdH/giphy.gif" width="25px"> | 💾 | [ ⬅️ Atras](https://github.com/brian-emarquez) |
| 018 | :heavy_check_mark: | [Plantillas](#plantillas) | <img src="https://media.giphy.com/media/QyyxtvcuD2Zn71yBis/giphy.gif" width="25px"> | <img src="https://media.giphy.com/media/n5D9zrPhi98Z59tsdH/giphy.gif" width="25px"> | 💾 | [ ⬅️ Atras](https://github.com/brian-emarquez) |
| 019 | :heavy_check_mark: | [Panel de Administrador](#panel-de-administrador) | <img src="https://media.giphy.com/media/QyyxtvcuD2Zn71yBis/giphy.gif" width="25px"> | <img src="https://media.giphy.com/media/n5D9zrPhi98Z59tsdH/giphy.gif" width="25px"> | 💾 | [ ⬅️ Atras](https://github.com/brian-emarquez) |
| 020 | :heavy_check_mark: | [ListView vistas basadas en clases](#listview-vistas-basadas-en-clases) | <img src="https://media.giphy.com/media/QyyxtvcuD2Zn71yBis/giphy.gif" width="25px"> | <img src="https://media.giphy.com/media/n5D9zrPhi98Z59tsdH/giphy.gif" width="25px"> | 💾 | [ ⬅️ Atras](https://github.com/brian-emarquez) |
| 021 | :heavy_check_mark: | [ListView II vistas basadas en clases](#listview-ii-vistas-basadas-en-clases) | <img src="https://media.giphy.com/media/QyyxtvcuD2Zn71yBis/giphy.gif" width="25px"> | <img src="https://media.giphy.com/media/n5D9zrPhi98Z59tsdH/giphy.gif" width="25px"> | 💾 | [ ⬅️ Atras](https://github.com/brian-emarquez) |
| 022 | :heavy_check_mark: | [Sobreescritura del metodo dispatch](#sobreescritura-del-metodo-dispatch) | <img src="https://media.giphy.com/media/QyyxtvcuD2Zn71yBis/giphy.gif" width="25px"> | <img src="https://media.giphy.com/media/n5D9zrPhi98Z59tsdH/giphy.gif" width="25px"> | 💾 | [ ⬅️ Atras](https://github.com/brian-emarquez) |
| 023 | :heavy_check_mark: | [Implementando decoradores](#implementando-decoradores) | <img src="https://media.giphy.com/media/QyyxtvcuD2Zn71yBis/giphy.gif" width="25px"> | <img src="https://media.giphy.com/media/n5D9zrPhi98Z59tsdH/giphy.gif" width="25px"> | 💾 | [ ⬅️ Atras](https://github.com/brian-emarquez) |
| 024 | :heavy_check_mark: | [Sobreescritura del metodo post](#sobreescritura-del-metodo-post) | <img src="https://media.giphy.com/media/QyyxtvcuD2Zn71yBis/giphy.gif" width="25px"> | <img src="https://media.giphy.com/media/n5D9zrPhi98Z59tsdH/giphy.gif" width="25px"> | 💾 | [ ⬅️ Atras](https://github.com/brian-emarquez) |

---


## Fundamentos Django

| Numeration   | Check  |    Topic     |   Quantization   |    Edit Gitpod   |    Downloads     |  link    |
|:------------:|:------:|:------------:|:----------------:|:----------------:|:----------------:|:--------:|
| A1 | :heavy_check_mark: | [Mysite ](#mysite) | <img src="https://media.giphy.com/media/UtoTtcO5EudVBWkWCo/giphy.gif" width="25px"> | <img src="https://media.giphy.com/media/HVAAGmBfhl6MfS69om/giphy.gif" width="25px"> | 💾 | [ ⬅️ Atras](https://github.com/brian-emarquez) |
| A2 | :heavy_check_mark: | [Forms Generic Views ](#forms-generic-views) | <img src="https://media.giphy.com/media/UtoTtcO5EudVBWkWCo/giphy.gif" width="25px"> | <img src="https://media.giphy.com/media/HVAAGmBfhl6MfS69om/giphy.gif" width="25px"> | 💾 | [ ⬅️ Atras](https://github.com/brian-emarquez) |
| A3 | :heavy_check_mark: | [Shell ](#shell) | <img src="https://media.giphy.com/media/UtoTtcO5EudVBWkWCo/giphy.gif" width="25px"> | <img src="https://media.giphy.com/media/HVAAGmBfhl6MfS69om/giphy.gif" width="25px"> | 💾 | [ ⬅️ Atras](https://github.com/brian-emarquez) |
| A4 | :heavy_check_mark: | [Static ](#static) | <img src="https://media.giphy.com/media/UtoTtcO5EudVBWkWCo/giphy.gif" width="25px"> | <img src="https://media.giphy.com/media/HVAAGmBfhl6MfS69om/giphy.gif" width="25px"> | 💾 | [ ⬅️ Atras](https://github.com/brian-emarquez) |
| A5 | :heavy_check_mark: | [Template ](#template) | <img src="https://media.giphy.com/media/UtoTtcO5EudVBWkWCo/giphy.gif" width="25px"> | <img src="https://media.giphy.com/media/HVAAGmBfhl6MfS69om/giphy.gif" width="25px"> | 💾 | [ ⬅️ Atras](https://github.com/brian-emarquez) |
| A6 | :heavy_check_mark: | [Vista plantillas](#vista-plantillas) | <img src="https://media.giphy.com/media/UtoTtcO5EudVBWkWCo/giphy.gif" width="25px"> | <img src="https://media.giphy.com/media/HVAAGmBfhl6MfS69om/giphy.gif" width="25px"> | 💾 | [ ⬅️ Atras](https://github.com/brian-emarquez) |
| A7 | :heavy_check_mark: | [Web dinamica](#web-dinamica) | <img src="https://media.giphy.com/media/UtoTtcO5EudVBWkWCo/giphy.gif" width="25px"> | <img src="https://media.giphy.com/media/HVAAGmBfhl6MfS69om/giphy.gif" width="25px"> | 💾 | [ ⬅️ Atras](https://github.com/brian-emarquez) |
| A8 | :heavy_check_mark: | [Web personal](#web-personal) | <img src="https://media.giphy.com/media/UtoTtcO5EudVBWkWCo/giphy.gif" width="25px"> | <img src="https://media.giphy.com/media/HVAAGmBfhl6MfS69om/giphy.gif" width="25px"> | 💾 | [ ⬅️ Atras](https://github.com/brian-emarquez) |

---

## Django API Rest Framework

| Numeration   | Check  |    Topic     |   Quantization  |    Edit Gitpod    |    Downloads   |  link   |
|:------------:|:------:|:------------:|:----------------:|:----------------:|:----------------:|:--------:|
| B1 | :heavy_check_mark: | [APP ](#app) | <img src="https://media.giphy.com/media/f8W1VYgiA6gBEfEPPl/giphy.gif" width="25px"> | <img src="https://media.giphy.com/media/cNYPz37tVqWA1UJtBf/giphy.gif" width="25px"> | 💾 | [ ⬅️ Atras](https://github.com/brian-emarquez) |
| B2 | :heavy_check_mark: | [REST API ](#rest-api) | <img src="https://media.giphy.com/media/f8W1VYgiA6gBEfEPPl/giphy.gif" width="25px"> | <img src="https://media.giphy.com/media/cNYPz37tVqWA1UJtBf/giphy.gif" width="25px"> | 💾 | [ ⬅️ Atras](https://github.com/brian-emarquez) |
| B3 | :heavy_check_mark: | [Serealizers ](#serealizers) | <img src="https://media.giphy.com/media/f8W1VYgiA6gBEfEPPl/giphy.gif" width="25px"> | <img src="https://media.giphy.com/media/cNYPz37tVqWA1UJtBf/giphy.gif" width="25px"> | 💾 | [ ⬅️ Atras](https://github.com/brian-emarquez) |
| B4 | :heavy_check_mark: | [Viewset ](#viewset) | <img src="https://media.giphy.com/media/f8W1VYgiA6gBEfEPPl/giphy.gif" width="25px"> | <img src="https://media.giphy.com/media/cNYPz37tVqWA1UJtBf/giphy.gif" width="25px"> | 💾 | [ ⬅️ Atras](https://github.com/brian-emarquez) |
| B5 | :heavy_check_mark: | [APIfeed ](#apifeed) | <img src="https://media.giphy.com/media/f8W1VYgiA6gBEfEPPl/giphy.gif" width="25px"> | <img src="https://media.giphy.com/media/cNYPz37tVqWA1UJtBf/giphy.gif" width="25px"> | 💾 | [ ⬅️ Atras](https://github.com/brian-emarquez) |
| B6 | :heavy_check_mark: | [AreaLogin ](#arealogin) | <img src="https://media.giphy.com/media/f8W1VYgiA6gBEfEPPl/giphy.gif" width="25px"> | <img src="https://media.giphy.com/media/cNYPz37tVqWA1UJtBf/giphy.gif" width="25px"> | 💾 | [ ⬅️ Atras](https://github.com/brian-emarquez) |
| B7 | :heavy_check_mark: | [filtrarUsuarios ](#filtrarusuarios) | <img src="https://media.giphy.com/media/f8W1VYgiA6gBEfEPPl/giphy.gif" width="25px"> | <img src="https://media.giphy.com/media/cNYPz37tVqWA1UJtBf/giphy.gif" width="25px"> | 💾 | [ ⬅️ Atras](https://github.com/brian-emarquez) |

---

## Django API Rest Framework Avanzando

Creación y consumo de APIs con Django REST Framework.

| Numeration   | Check  |    Topic     |   Quantization  |    Edit Gitpod    |    Downloads   |  link   |
|:------------:|:------:|:------------:|:----------------:|:----------------:|:----------------:|:--------:|
| C1 | :heavy_check_mark: | [REST API avanzado](#rest-api-avanzado) | <img src="https://media.giphy.com/media/f8W1VYgiA6gBEfEPPl/giphy.gif" width="25px"> | <img src="https://media.giphy.com/media/cNYPz37tVqWA1UJtBf/giphy.gif" width="25px"> | 💾 | [ ⬅️ Atras](https://github.com/brian-emarquez) |
| C2 | :heavy_check_mark: | [REST API avanzado enlistarUsuarios](#rest-api-avanzado-enlistarusuarios) | <img src="https://media.giphy.com/media/f8W1VYgiA6gBEfEPPl/giphy.gif" width="25px"> | <img src="https://media.giphy.com/media/cNYPz37tVqWA1UJtBf/giphy.gif" width="25px"> | 💾 | [ ⬅️ Atras](https://github.com/brian-emarquez) |
| C3 | :heavy_check_mark: | [REST API avanzado ModeloUsuario](#rest-api-avanzado-modelousuario) | <img src="https://media.giphy.com/media/f8W1VYgiA6gBEfEPPl/giphy.gif" width="25px"> | <img src="https://media.giphy.com/media/cNYPz37tVqWA1UJtBf/giphy.gif" width="25px"> | 💾 | [ ⬅️ Atras](https://github.com/brian-emarquez) |
| C4 | :heavy_check_mark: | [REST API avanzado superuser](#rest-api-avanzado-superuser) | <img src="https://media.giphy.com/media/f8W1VYgiA6gBEfEPPl/giphy.gif" width="25px"> | <img src="https://media.giphy.com/media/cNYPz37tVqWA1UJtBf/giphy.gif" width="25px"> | 💾 | [ ⬅️ Atras](https://github.com/brian-emarquez) |
| C5 | :heavy_check_mark: | [RetrieveUpdatePartialUpdateDestroy](#retrieveupdatepartialupdatedestroy) | <img src="https://media.giphy.com/media/f8W1VYgiA6gBEfEPPl/giphy.gif" width="25px"> | <img src="https://media.giphy.com/media/cNYPz37tVqWA1UJtBf/giphy.gif" width="25px"> | 💾 | [ ⬅️ Atras](https://github.com/brian-emarquez) |

---

## Instalador

<table align="center">
  <tr>
    <td align="center" style="padding:0;width:50%;">
      <img align="center" style="padding:0;" src="./Images/fractal001.gif" />
    </td>
  </tr>
</table>

📦 [Install Django](https://www.djangoproject.com/) Django makes it easier to build better web apps more quickly and with less code.<br>
📦 [Install PyCharm](https://www.jetbrains.com/es-es/pycharm/download/#section=windows) IDE de Python
para desarrolladores profesionales. <br>
📦 [Install Python](https://www.python.org/) Python is a programming language that lets you work quickly
and integrate systems more effectively.<br>
📦 [PIP](https://pypi.org/project/pip/) Encuentre, instale y publique paquetes de Python con el Índice de paquetes de Python <br>
📦 [Postman](https://www.postman.com/) Postman <br>
📦 [PostgreSQL](https://www.postgresql.org/) The World's Most Advanced Open Source Relational Database  - [Repository Postgres](https://github.com/brian-emarquez/PostgreSQL-Training)

---

##  Modelo Vista Controlador 

- Model Template View
![django](./Images/MTV1.jpg)

---

## Características

- Un mapeador objeto-relacional.
- Aplicaciones "enchufables" que pueden instalarse en cualquier página gestionada con Django.
- Una API de base de datos robusta.
- Un sistema incorporado de "vistas genéricas" que ahorra tener que escribir la lógica de ciertas tareas comunes.
- Un sistema extensible de plantillas basado en etiquetas, con herencia de plantillas.
- Un despachador de URLs basado en expresiones regulares.
- Soporte de internacionalización, incluyendo traducciones incorporadas de la interfaz de administración.

---

## Principales Comandos

_Crear Proyecto_

```bash
django-admin startproject nombreProyecto
```

_Crear Aplicacion_

```bash
python manage.py startapp nombreAplicacion
```

_Crear Entorno Virtual Windows - Linux_

```bash
python -m venv env
```

_Activar Entorno Virtual_

_Windows_
```bash
env\Scripts\activate
```

_Linux_
```bash
source env/bin/activate
```

_Generar las migraciones_

```bash
python manage.py makemigrations
```

_Aplicar las migraciones a la base de datos_

```bash
python manage.py migrate
```

_Actualiza Django_

```bash
pip install --upgrade Django
```

_Actualizar PIP_

```bash
pip install --upgrade pip
```

_Instalar Django_

```bash
pip install Django
```

_Instalar requirements.txt_

```bash
pip install -r requirements.txt
```

_Version de Django_

```bash
python -m django --version
```

_Ejecutar Servidor Django_

```bash
python manage.py runserver
```

_Check de la Aplicacion_

```bash
python manage.py check nombreAplicacion
```

_Generar Codigo SQL_

```bash
python manage.py sqlmigrate nombreAplicacion 000n
```

_mysqlclient_

```bash
pip install mysqlclient
```

_SQL Server (mssql-django)_

```bash
pip install mssql-django
```

_Crear listado de requerimientos_

```bash
pip freeze > requirements.txt
```

_Crear un superusuario_

```bash
python manage.py createsuperuser
```

_Shell_

```bash
python manage.py shell
```

---

## Base de datos

_Principales conectores a gestores de base de datos_

### Crear Super Usuario

```bash
python manage.py createsuperuser
```

### Conector PostgreSQL

_Driver_
```bash
pip install psycopg2
```

```bash
pip install psycopg2-binary
```

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'articulosclientes',
        'USER': 'briandb',
        'PASSWORD': 'briandb',
        'HOST': '127.0.0.1',
        'PORT': '5432',
    }
}
```

### Conector Mysql/MariaDb 

```
pip3 install mariadb
```

```
pip install mysqlclient
```

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'articulosclientes',
        'USER': 'briandb',
        'PASSWORD': 'briandb',
        'HOST': '127.0.0.1',
        'PORT': 3307,
    }
}
```
### Conector SQLSERVER

_Driver_

[ODBC Driver 17 for SQL Server](https://www.microsoft.com/es-es/download/details.aspx?id=56567)

_Libreria_

```
pip install mssql-django
```

_Conectar Python Django con SQL Server_

```python
DATABASES = {
    'default': {
        'ENGINE': 'mssql',
        'NAME': 'db_almacen',
        'USER': 'usr_almacen',
        'PASSWORD': 'mipassword',
        'HOST': '127.0.0.1',
        'PORT': '1433',

        'OPTIONS': {
            'driver': 'ODBC Driver 17 for SQL Server',
        },
    }
}
```

| Carpeta                    | Link         |     Home   |  Code       | Version | Estado |
|----------------------------|:-----------:|:-----------:|:-----------:|:-----------:|:-----------:|
| [Base de Datos Config](Data_Base_Config) | ✔️ | [⬅️ Atras](#tabla-de-contenidos) | yes | yes | ✔️ |

---
## Manejo de datos por Consola

### Insertar datos BBDD - Consola

```python
from nombreAplicacion.models import nombreTabla
art=nombreTabla(item1='nombre', item2='nombre', item3=numero)
art.save()
#art2= nombreTabla.objects.create(item1="nombre", item2="campo", item3=numero)   
```
### Actualizar datos BBDD - Consola

```python
from nombreAplicacion.models import nombreTabla
art.precio=100 
art.save()
```

### Borrar datos BBDD - Consola

```python
from nombreAplicacion.models import nombreTabla
variableborrar=nombreTabla.objects.get(id=3) 
variableborrar.delete()
```
---


## Arquitectura

Aunque Django está fuertemente inspirado en la filosofía de desarrollo Modelo Vista Controlador, sus desarrolladores declaran públicamente que no se sienten especialmente atados a observar estrictamente ningún paradigma particular, y en cambio prefieren hacer "lo que les parece correcto". Como resultado, por ejemplo, lo que se llamaría "controlador" en un "verdadero" framework MVC se llama en Django "vista", y lo que se llamaría "vista" se llama "plantilla". [WIKIPEDIA](https://es.wikipedia.org/wiki/Django_(framework)).<br>

- Presentacion
- Control
- Mediator
- Entity
- Foundation

---

## Jerarquia u orden de llamadas desde plantilla

-   Diccionario
-   Atributo
-   Metodo
-   Indice de lista

---

## API FORM

```python
from nombreAplicacion.forms import FormularioContacto
miformulario = FormularioContacto()
```

_Mostrar Formulario_

```python
print(miformulario)
```

| Carpeta                    | Link         |     Home   |  Code       | Version | Estado |
|----------------------------|:-----------:|:-----------:|:-----------:|:-----------:|:-----------:|
| [API FORM](https://github.com/brian-emarquez/Python-Django/tree/master/API_Forms) | ✔️ | [⬅️ Atras](#tabla-de-contenidos) | yes | yes | ✔️ |

---

## Proyecto vs Aplicacion

![django](./Images/proyectoApliacion.png)

## Pycharm

_Pagina Principal_ [ JETBRAINS](https://www.jetbrains.com/es-es/pycharm/).<br>

![django](./Images/pycharm.png)

### Configuración Entorno Pycharm

_Pantalla de creacion de Proyecto_

![django](./Images/conf.png)

- Carpeta
    -   app : aqui se coloca todos los archivos
    -   env : aqui se coloca la version Python

---
## Envio de Email
_Agregar en el archivo settings.py_

```python
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST="smtp.gmail.com"
EMAIL_PORT=587
EMAIL_HOST_USER="tuemail@gmail.com"
EMAIL_HOST_PASSWORD="tupassword"
EMAIL_USE_TLS = True
EMAIL_USE_SSL = False
```

- Ingresar al Shell para las Pruebas
```
from django.core.mail import send_mail   
```
```
send_mail('el asunto', 'mensaje del correo', 'tu correo', ['correo destinatario'], fail_silently=False,)
```

| Carpeta                    | Link |     Home   |  Code | Version | Estado |
|----------------------------|:-----------:|:-----------:|:-----------:|:-----------:|:-----------:|
| [Envio de Email](https://github.com/brian-emarquez/Python-Django/tree/master/Tienda_Online/TiendaOnline_EnvioEmails) | ✔️ | [⬅️ Atras](#tabla-de-contenidos) | yes | yes | ✔️ |

---
## Models 

Un modelo es la fuente única y definitiva de información sobre sus datos. Contiene los campos y comportamientos esenciales de los datos que está almacenando. Generalmente, cada modelo se asigna a una sola tabla de base de datos.
[DOCS.DJANGOPROJECT](https://docs.djangoproject.com/en/stable/topics/db/models/).<br>

![django](./Images/models.png)

| Carpeta                    | Link |     Home   |  Code | Version | Estado |
|----------------------------|:-----------:|:-----------:|:-----------:|:-----------:|:-----------:|
| [Model](https://github.com/brian-emarquez/Python-Django/tree/master/Models) | ✔️ | [⬅️ Atras](#tabla-de-contenidos) | yes | yes | ✔️ |
| [Model Relaciones](https://github.com/brian-emarquez/Python-Django/tree/master/Models_II_Relaciones) | ✔️ | [⬅️ Atras](#tabla-de-contenidos) | yes | yes | ✔️ |


---

## ORM

Un ORM es un modelo de programación que permite mapear las estructuras de una base de datos relacional (SQL Server, Oracle, MySQL, etc.), en adelante RDBMS (Relational Database Management System), sobre una estructura lógica de entidades con el objeto de simplificar y acelerar el desarrollo de nuestras aplicaciones.


| Carpeta                    | Link |     Home   |  Code | Version | Estado |
|----------------------------|:-----------:|:-----------:|:-----------:|:-----------:|:-----------:|
| [ORM I](https://github.com/brian-emarquez/Python-Django/tree/master/ORM) | ✔️ | [⬅️ Atras](#tabla-de-contenidos) | yes | yes | ✔️ |
| [ORM II](https://github.com/brian-emarquez/Python-Django/tree/master/ORM_II) | ✔️ | [⬅️ Atras](#tabla-de-contenidos) | yes | yes | ✔️ |

---

## Archivos estaticos

- Archivos Estaticos
  
[Documentacion Django](https://docs.djangoproject.com/en/stable/howto/static-files/) Archivos Estaticos.<br>
  
- Bootstrap

[Bootstrap](https://getbootstrap.com/docs/5.0/getting-started/download/) Descargar Bootstrap.<br>

- Ejemplo

[w3schools](https://www.w3schools.com/bootstrap4/bootstrap_get_started.asp) Ejemplo.<br>

| Carpeta                    | Link |     Home   |  Code | Version | Estado |
|----------------------------|:-----------:|:-----------:|:-----------:|:-----------:|:-----------:|
| [Archivos_estaticos](https://github.com/brian-emarquez/Python-Django/tree/master/Archivos_estaticos) | ✔️ | [⬅️ Atras](#tabla-de-contenidos) | yes | yes | ✔️ |


---
## Views

* VIEW
_Modelo Vista controlador_
```
M = Modelo (Base de Datos)
V = Vista
C = Controlador (Funciones)
```

_Modelo Vista Template_

```
M = Modelo (Base de Datos)
V = Vista (Funciones)
T = Template (Pantallas)
```

| Carpeta                    | Link |     Home   |  Code | Version | Estado |
|----------------------------|:-----------:|:-----------:|:-----------:|:-----------:|:-----------:|
| [Mi Primera View](https://github.com/brian-emarquez/Python-Django/tree/master/Mi_primera_view) | ✔️ | [⬅️ Atras](#tabla-de-contenidos) | yes | yes | ✔️ |

---
## Parametros

| Carpeta                    | Link |     Home   |  Code | Version | Estado |
|----------------------------|:-----------:|:-----------:|:-----------:|:-----------:|:-----------:|
| [Parametros URL](https://github.com/brian-emarquez/Python-Django/tree/master/ParametroURL) | ✔️ | [⬅️ Atras](#tabla-de-contenidos) | yes | yes | ✔️ |
| [Parametros En URL](https://github.com/brian-emarquez/Python-Django/tree/master/ParametrosEnURL) | ✔️ | [⬅️ Atras](#tabla-de-contenidos) | yes | yes | ✔️ |

---
## Plantillas

| Carpeta                    | Link |     Home   |  Code | Version | Estado |
|----------------------------|:-----------:|:-----------:|:-----------:|:-----------:|:-----------:|
| [Plantillas I](https://github.com/brian-emarquez/Python-Django/tree/master/Plantillas/Plantillas) | ✔️ | [⬅️ Atras](#tabla-de-contenidos) | yes | yes | ✔️ |
| [Plantillas II](https://github.com/brian-emarquez/Python-Django/tree/master/Plantillas/PlantillasII) | ✔️ | [⬅️ Atras](#tabla-de-contenidos) | yes | yes | ✔️ |
| [Plantillas III](https://github.com/brian-emarquez/Python-Django/tree/master/Plantillas/PlantillasIII) | ✔️ | [⬅️ Atras](#tabla-de-contenidos) | yes | yes | ✔️ |
| [Plantillas IV](https://github.com/brian-emarquez/Python-Django/tree/master/Plantillas/PlantillasIV) | ✔️ | [⬅️ Atras](#tabla-de-contenidos) | yes | yes | ✔️ |
| [Plantillas V](https://github.com/brian-emarquez/Python-Django/tree/master/Plantillas/PlantillasV) | ✔️ | [⬅️ Atras](#tabla-de-contenidos) | yes | yes | ✔️ |
| [Plantillas VI](https://github.com/brian-emarquez/Python-Django/tree/master/Plantillas/PlantillasVI) | ✔️ | [⬅️ Atras](#tabla-de-contenidos) | yes | yes | ✔️ |
| [Templates I](https://github.com/brian-emarquez/Python-Django/tree/master/Templates_I) | ✔️ | [⬅️ Atras](#tabla-de-contenidos) | yes | yes | ✔️ |
| [Templates II](https://github.com/brian-emarquez/Python-Django/tree/master/Templates_II) | ✔️ | [⬅️ Atras](#tabla-de-contenidos) | yes | yes | ✔️ |
| [Templates Integrando Plantilla AdminLTE 3](https://github.com/brian-emarquez/Python-Django/tree/master/Templates_III_%20Integrando_Platntilla_adminLT3) | ✔️ | [⬅️ Atras](#tabla-de-contenidos) | yes | yes | ✔️ |

---

## Panel de Administrador

| Carpeta                    | Link |     Home   |  Code | Version | Estado |
|----------------------------|:-----------:|:-----------:|:-----------:|:-----------:|:-----------:|
| [Panel de Administracion](https://github.com/brian-emarquez/Python-Django/tree/master/panel_administrador) | ✔️ | [⬅️ Atras](#tabla-de-contenidos) | yes | yes | ✔️ |


## ListView vistas basadas en clases


| Carpeta                    | Link |     Home   |  Code | Version | Estado |
|----------------------------|:-----------:|:-----------:|:-----------:|:-----------:|:-----------:|
| [ListView_vistas_basadas_en_clases](https://github.com/brian-emarquez/Python-Django/tree/master/ListView_vistas_basadas_en_clases) | ✔️ | [⬅️ Atras](#tabla-de-contenidos) | yes | yes | ✔️ |

---

## ListView II vistas basadas en clases


| Carpeta                    | Link |     Home   |  Code | Version | Estado |
|----------------------------|:-----------:|:-----------:|:-----------:|:-----------:|:-----------:|
| [ListView II_vistas_basadas_en_clases](https://github.com/brian-emarquez/Python-Django/tree/master/ListView_II_Vistas_basadas_en_clases) | ✔️ | [⬅️ Atras](#tabla-de-contenidos) | yes | yes | ✔️ |

---

## Sobreescritura del metodo dispatch 

| Carpeta                    | Link |     Home   |  Code | Version | Estado |
|----------------------------|:-----------:|:-----------:|:-----------:|:-----------:|:-----------:|
| [Sobreescritura del metodo dispatch](https://github.com/brian-emarquez/Python-Django/tree/master/Sobreescritura_del_metodo_dispatch) | ✔️ | [⬅️ Atras](#tabla-de-contenidos) | yes | yes | ✔️ |

---

## Implementando decoradores

_Documentacion_

[Decoradores Django](https://pywombat.com/articles/decoradores-django)

| Carpeta                    | Link |     Home   |  Code | Version | Estado |
|----------------------------|:-----------:|:-----------:|:-----------:|:-----------:|:-----------:|
| [Implementando decoradores](https://github.com/brian-emarquez/Python-Django/tree/master/Implementando_decoradores) | ✔️ | [⬅️ Atras](#tabla-de-contenidos) | yes | yes | ✔️ |


## Sobreescritura del metodo post

|Number   | Carpeta                    | Link |     Home   |  Code | Version | Estado |
|:-------:|----------------------------|:-----------:|:-----------:|:-----------:|:-----------:|:-----------:|
| 024 | [Sobreescritura del metodo post](https://github.com/brian-emarquez/Python-Django/tree/master/Sobreescritura_del_metodo_post) | ✔️ | [⬅️ Atras](#tabla-de-contenidos) | yes | yes | ✔️ |


---

## Mysite

- Solicitudes y respuestas
- Modelos y sitio de administración 

Mas Informacion documentacion [docs.djangoproject](https://docs.djangoproject.com/en/stable/)


|Number   | Carpeta                    | Link        |   Code      | Version     | Estado      |  Home     |
|:-------:|----------------------------|:-----------:|:-----------:|:-----------:|:-----------:|:---------:|
| A1 | [Mysite](https://github.com/brian-emarquez/Python-Django/tree/master/mysite) | ✔️ | yes | yes | ✔️ | [⬅️ Atras](#fundamentos-django) |


## SHELL - Demo

```
python manage.py shell
```

```
>>> Post.objects.first()
```

```
>>> Post.objects.get() 
```

```
>>> post = Post.objects.create(title="Mi segundo Blog", content="Contenido de segundo blog")
>>> post.title = "otro blog"
>>> post.save()
```

## Forms Generic Views

|Number   | Carpeta                    | Link        |   Code      | Version     | Estado      |  Home     |
|:-------:|----------------------------|:-----------:|:-----------:|:-----------:|:-----------:|:---------:|
| A2 | [Forms Generic Views](https://github.com/brian-emarquez/Python-Django/tree/master/formsGenericViews) | ✔️ | yes | yes | ✔️ | [⬅️ Atras](#fundamentos-django) |


## Shell

|Number   | Carpeta                    | Link        |   Code      | Version     | Estado      |  Home     |
|:-------:|----------------------------|:-----------:|:-----------:|:-----------:|:-----------:|:---------:|
| A3 | [Shell](https://github.com/brian-emarquez/Python-Django/tree/master/shell) | ✔️ | yes | yes | ✔️ | [⬅️ Atras](#fundamentos-django) |

## Static

|Number   | Carpeta                    | Link        |   Code      | Version     | Estado      |  Home     |
|:-------:|----------------------------|:-----------:|:-----------:|:-----------:|:-----------:|:---------:|
| A4 | [Static](https://github.com/brian-emarquez/Python-Django/tree/master/static) | ✔️ | yes | yes | ✔️ | [⬅️ Atras](#fundamentos-django) |

## Template

|Number   | Carpeta                    | Link        |   Code      | Version     | Estado      |  Home     |
|:-------:|----------------------------|:-----------:|:-----------:|:-----------:|:-----------:|:---------:|
| A5 | [Template](https://github.com/brian-emarquez/Python-Django/tree/master/templates) | ✔️ | yes | yes | ✔️ | [⬅️ Atras](#fundamentos-django) |

## Vista plantillas

|Number   | Carpeta                    | Link        |   Code      | Version     | Estado      |  Home     |
|:-------:|----------------------------|:-----------:|:-----------:|:-----------:|:-----------:|:---------:|
| A6 | [Vista plantillas](https://github.com/brian-emarquez/Python-Django/tree/master/vistasPlantillas) | ✔️ | yes | yes | ✔️ | [⬅️ Atras](#fundamentos-django) |

## Web dinamica

|Number   | Carpeta                    | Link        |   Code      | Version     | Estado      |  Home     |
|:-------:|----------------------------|:-----------:|:-----------:|:-----------:|:-----------:|:---------:|
| A7 | [Web Dinamica](https://github.com/brian-emarquez/Python-Django/tree/master/webDinamica) | ✔️ | yes | yes | ✔️ | [⬅️ Atras](#fundamentos-django) |

## Web personal 

|Number   | Carpeta                    | Link        |   Code      | Version     | Estado      |  Home     |
|:-------:|----------------------------|:-----------:|:-----------:|:-----------:|:-----------:|:---------:|
| A8 | [Web personal](https://github.com/brian-emarquez/Python-Django/tree/master/webpersonal) | ✔️ | yes | yes | ✔️ | [⬅️ Atras](#fundamentos-django) |


---

**Django API REST Framework**

<table align="center">
  <tr>
    <td align="center" style="padding:0;width:50%;">
      <img align="center" style="padding:0;" src="./Images/REST.png" />
    </td>
  </tr>
</table>

Documentacion [Django Api REST Framework ](https://www.django-rest-framework.org/)


## APP

|Number   | Carpeta                    | Link        |   Code      | Version     | Estado      |  Home     |
|:-------:|----------------------------|:-----------:|:-----------:|:-----------:|:-----------:|:---------:|
| B1 | [APP](https://github.com/brian-emarquez/Python-Django/tree/master/App) | ✔️ | yes | yes | ✔️ | [⬅️ Atras](#django-api-rest-framework) |

## REST API

|Number   | Carpeta                    | Link        |   Code      | Version     | Estado      |  Home     |
|:-------:|----------------------------|:-----------:|:-----------:|:-----------:|:-----------:|:---------:|
| B2 | [REST API](https://github.com/brian-emarquez/Python-Django/tree/master/REST_API) | ✔️ | yes | yes | ✔️ | [⬅️ Atras](#django-api-rest-framework) |

## Serealizers

|Number   | Carpeta                    | Link        |   Code      | Version     | Estado      |  Home     |
|:-------:|----------------------------|:-----------:|:-----------:|:-----------:|:-----------:|:---------:|
| B3 | [Serealizers](https://github.com/brian-emarquez/Python-Django/tree/master/Serealizers) | ✔️ | yes | yes | ✔️ | [⬅️ Atras](#django-api-rest-framework) |


## Viewset

|Number   | Carpeta                    | Link        |   Code      | Version     | Estado      |  Home     |
|:-------:|----------------------------|:-----------:|:-----------:|:-----------:|:-----------:|:---------:|
| B4 | [Viewset](https://github.com/brian-emarquez/Python-Django/tree/master/viewSets) | ✔️ | yes | yes | ✔️ | [⬅️ Atras](#django-api-rest-framework) |


## APIfeed

|Number   | Carpeta                    | Link        |   Code      | Version     | Estado      |  Home     |
|:-------:|----------------------------|:-----------:|:-----------:|:-----------:|:-----------:|:---------:|
| B5 | [APIfeed](https://github.com/brian-emarquez/Python-Django/tree/master/APIfeed) | ✔️ | yes | yes | ✔️ | [⬅️ Atras](#django-api-rest-framework) |

## AreaLogin

|Number   | Carpeta                    | Link        |   Code      | Version     | Estado      |  Home     |
|:-------:|----------------------------|:-----------:|:-----------:|:-----------:|:-----------:|:---------:|
| B6 | [AreaLogin](https://github.com/brian-emarquez/Python-Django/tree/master/AreaLogin) | ✔️ | yes | yes | ✔️ | [⬅️ Atras](#django-api-rest-framework) |


## filtrarUsuarios

|Number   | Carpeta                    | Link        |   Code      | Version     | Estado      |  Home     |
|:-------:|----------------------------|:-----------:|:-----------:|:-----------:|:-----------:|:---------:|
| B7 | [filtrarUsuarios](https://github.com/brian-emarquez/Python-Django/tree/master/filtrarUsuarios) | ✔️ | yes | yes | ✔️ | [⬅️ Atras](#django-api-rest-framework) |

---

<table align="center">
  <tr>
    <td align="center" style="padding:0;width:50%;">
      <img align="center" style="padding:0;" src="./Images/Django-REST-Framework.png" />
    </td>
  </tr>
</table>

## REST API avanzado

|Number   | Carpeta                    | Link        |   Code      | Version     | Estado      |  Home     |
|:-------:|----------------------------|:-----------:|:-----------:|:-----------:|:-----------:|:---------:|
| C1 | [REST API avanzado](https://github.com/brian-emarquez/Python-Django/tree/master/REST_API_avanzado) | ✔️ | yes | yes | ✔️ | [⬅️ Atras](#django-api-rest-framework-avanzando) |


## REST API avanzado enlistarUsuarios

|Number   | Carpeta                    | Link        |   Code      | Version     | Estado      |  Home     |
|:-------:|----------------------------|:-----------:|:-----------:|:-----------:|:-----------:|:---------:|
| C2 | [REST API avanzado enlistarUsuarios](https://github.com/brian-emarquez/Python-Django/tree/master/REST_API_avanzado_enlistarUsuarios) | ✔️ | yes | yes | ✔️ | [⬅️ Atras](#django-api-rest-framework-avanzando) |

## REST API avanzado ModeloUsuario

|Number   | Carpeta                    | Link        |   Code      | Version     | Estado      |  Home     |
|:-------:|----------------------------|:-----------:|:-----------:|:-----------:|:-----------:|:---------:|
| C3 | [REST API avanzado ModeloUsuario](https://github.com/brian-emarquez/Python-Django/tree/master/REST_API_avanzado_ModeloUsuario) | ✔️ | yes | yes | ✔️ | [⬅️ Atras](#django-api-rest-framework-avanzando) |


## REST API avanzado superuser

|Number   | Carpeta                    | Link        |   Code      | Version     | Estado      |  Home     |
|:-------:|----------------------------|:-----------:|:-----------:|:-----------:|:-----------:|:---------:|
| C4 | [REST API avanzado superuser](https://github.com/brian-emarquez/Python-Django/tree/master/REST_API_avanzado_superuser) | ✔️ | yes | yes | ✔️ | [⬅️ Atras](#django-api-rest-framework-avanzando) |

## RetrieveUpdatePartialUpdateDestroy

|Number   | Carpeta                    | Link        |   Code      | Version     | Estado      |  Home     |
|:-------:|----------------------------|:-----------:|:-----------:|:-----------:|:-----------:|:---------:|
| C5 | [RetrieveUpdatePartialUpdateDestroy](https://github.com/brian-emarquez/Python-Django/tree/master/RetrieveUpdatePartialUpdateDestroy) | ✔️ | yes | yes | ✔️ | [⬅️ Atras](#django-api-rest-framework-avanzando) |

---

## Otros Proyectos

| Proyecto | Carpeta |
|----------|---------|
| Primer proyecto | [PrimerProyecto](./PrimerProyecto) |
| Primera pagina | [PrimeraPagina](./PrimeraPagina) |
| Proyecto Web (I - XVII) | [Proyecto_Web](./Proyecto_Web) |
| Tienda Online | [Tienda_Online](./Tienda_Online) |
| Creando nuestro primer listado | [Creando_nuestro_primer_listado_en_django](./Creando_nuestro_primer_listado_en_django) |
| Base de datos | [Data_Base](./Data_Base) |
| Perfil de usuario | [PerfilUsuario](./PerfilUsuario) |
| Django REST Framework: tutorial y modelos | [Django-rest-framework](./Django-rest-framework) |
| JWT con Simple JWT | [jwtsimple](./jwtsimple) |
| JWT con Pipenv | [jwt2](./jwt2) |
| JWT personalizada | [jwtpersonalizada](./jwtpersonalizada) |
| Redis con Django | [redis_django](./redis_django) |
| WebSocket con Channels | [webSocket](./webSocket) |
| Docker con Django y PostgreSQL | [Docker_Django](./Docker_Django) |
| Arbol de Merkle (Python) | [Merkle](./Merkle) |
| Recursos: JET y ReDoc | [ResourcesInstallingConfiguration](./ResourcesInstallingConfiguration) |

---

## Compilador Online (Python)

[www.programiz.com](https://www.programiz.com/python-programming/online-compiler/?ref=225a29ac)

## Ubuntu (Adicional)

*Procesos en Ubuntu*

```bash
ps aux
```

Ubuntu - [procesos en ejecución en Linux](https://howtoforge.es/como-ver-los-procesos-en-ejecucion-en-linux/#:~:text=El%20comando%20ps%20puede%20listar,Linux%20con%20la%20opci%C3%B3n%20%2De.&text=La%20salida%20de%20ps%20nos,se%20est%C3%A1%20ejecutando%20el%20proceso).

*PostgreSQL*

Cómo conectar una base de datos - [PostgreSQL con Django](https://cosasdedevs.com/posts/como-conectar-una-base-de-datos-postgresql-con-django/).


## Books

<table>

  <tr>
      <td>Server</td>
      <td>Name</td>
      <td>Authors</td>
      <td>Editorial</td>
      <td>ISBN</td>
      <td>Link</td>
  </tr>

  <tr>
      <td>OneDrive</td>
      <td>Lightweight Django</td>
      <td>Julia Elman, Mark Lavin</td>
      <td>O'REILLY</td>
      <td> 978-1-491-94594-0</td>
      <td><a href="https://ucsmedu-my.sharepoint.com/:b:/g/personal/47092136_ucsm_edu_pe/EQeNs6BGoM9ItgPgwJwK0xkBFIDhN9ChVugFrms984V5bw?e=SeRB5w">Lightweight Django</a></td>
  </tr>

</table>

## Spotify Python

Music Python [List on Spotify](https://open.spotify.com/playlist/11AwbhmXyh2jKlsHmaxcP9)

---

## Paypal

☕ Invitame un Cafe  [PAYPAL](https://www.paypal.com/donate?hosted_button_id=98U3T62494H9Y) 🍵

---

## Licencia

Distribuido bajo la licencia MIT. Consulta el archivo [LICENCE](./LICENCE).

<p align="center">
  <img src="./Images/tunel.gif" alt="Tunel" />
</p>
