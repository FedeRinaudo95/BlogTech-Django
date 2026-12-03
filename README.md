
# BlogTech - Blog Web con Django

## Descripción

BlogTech es una aplicación web desarrollada con Python y Django como proyecto final del curso de Python.

Permite gestionar publicaciones, cargar imágenes y administrar usuarios mediante un sistema de autenticación.

## Tecnologías utilizadas

- Python 3.13
- Django 5.2
- SQLite
- HTML y CSS
- Pillow
- python-decouple
- Git y GitHub

## Funcionalidades

- Listar publicaciones.
- Visualizar el detalle de cada publicación.
- Crear, editar y eliminar publicaciones.
- Subir imágenes a los artículos.
- Registrar nuevos usuarios.
- Iniciar y cerrar sesión.
- Restringir operaciones a usuarios autenticados.
- Permitir que solamente el autor edite o elimine sus publicaciones.
- Administrar publicaciones desde Django Admin.

## Instalación

### 1. Clonar el repositorio

```bash
git clone https://github.com/FedeRinaudo95/BlogTech-Django.git
cd BlogTech-Django
```

### 2. Crear un entorno virtual

```bash
python3 -m venv .venv
```

Activarlo en macOS o Linux:

```bash
source .venv/bin/activate
```

En Windows:

```powershell
.venv\Scripts\activate
```

### 3. Instalar las dependencias

```bash
python -m pip install -r requirements.txt
```

### 4. Configurar las variables de entorno

Copiar el archivo `.env.example` a un archivo llamado `.env`.

Generar una clave secreta con:

```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

Colocar esa clave en la variable `SECRET_KEY` del archivo `.env`.

### 5. Preparar la base de datos

```bash
python manage.py migrate
```

### 6. Crear un administrador (opcional)

```bash
python manage.py createsuperuser
```

### 7. Iniciar el servidor

```bash
python manage.py runserver
```

Abrir en el navegador:

http://127.0.0.1:8000/

## Uso

Los visitantes pueden visualizar publicaciones y registrarse.

Los usuarios autenticados pueden crear publicaciones y administrar sus propios artículos.

El panel administrativo está disponible en:

http://127.0.0.1:8000/admin/

## Base de datos e imágenes

La base de datos `db.sqlite3` y la carpeta `media/` no se incluyen en el repositorio.

La base de datos se crea ejecutando las migraciones.

Las imágenes pueden cargarse desde el formulario de creación de publicaciones.

## Autor

Federico Rinaudo

Proyecto final del curso de Python.
