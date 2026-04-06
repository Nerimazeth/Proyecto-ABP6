Instrucciones ya ejecutadas previamente, solo faltaría iniciar desde la terminal con "python manage.py runserver" sin las comillas. una vez ejecutado dirigirse a http://127.0.0.1:8000/admin/ en el navegador web. De querer iniciar sesión hacerlo en la esquina superior derecha usando el usuario y contraseña  admin/admin respectivamente.



INSTRUCCIONES DE CONFIGURACIÓN Y EJECUCIÓN DEL PROYECTO (VSCODE) (Ya Ejecutadas en la carpeta)

Requisitos previos: Tener Python instalado y tu editor VSCode abierto en la carpeta raíz donde deseas crear el proyecto.

Paso 1: Abre una nueva terminal en VSCode (Ctrl + Ñ o Terminal -> New Terminal).

Paso 2: Crea un entorno virtual para instalar las dependencias de forma aislada.
Comando: python -m venv venv

Paso 3: Activa el entorno virtual.
- En Windows: venv\Scripts\activate
- En Mac/Linux: source venv/bin/activate

Paso 4: Instala el framework Django.
Comando: pip install django

Paso 5: Inicia el proyecto principal y la aplicación.
Comando 1: django-admin startproject concesionaria . 
(Importante: El punto al final evita que se creen carpetas anidadas dobles).
Comando 2: python manage.py startapp vehiculos

Paso 6: Construye la estructura de carpetas y reemplaza/crea los archivos con los códigos correspondientes (settings.py, models.py, admin.py, forms.py, views.py, urls.py y los HTML dentro de templates).

Paso 7: Crea y aplica las migraciones para inicializar la base de datos (SQLite).
Comando 1: python manage.py makemigrations
Comando 2: python manage.py migrate

Paso 8: Crea un superusuario para acceder al panel administrativo de Django.
Comando: python manage.py createsuperuser
(El terminal te pedirá nombre de usuario, correo y contraseña. La contraseña no se verá mientras la escribes).

Paso 9: Ejecuta el servidor local.
Comando: python manage.py runserver

Paso 10: Abre tu navegador web y visita la dirección http://127.0.0.1:8000/. Para el panel de administración, ingresa a http://127.0.0.1:8000/admin/.