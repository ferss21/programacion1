# Manual paso a paso · Tu primera página con Django

Al terminar podrás instalar el proyecto, abrirlo en tu navegador y agregar un club. La práctica usa Python, HTML y datos de ejemplo guardados en `proyecto/views.py`.

## 1. Instala las herramientas

En Windows, descarga Python 3.14 desde [Python.org](https://www.python.org/downloads/). Si el instalador ofrece **Add Python to PATH**, marca esa opción. Abre una ventana nueva de **PowerShell** desde el menú Inicio y comprueba la instalación con `py -3.14 --version`. Debe aparecer `Python 3.14.x`. Si tu instalación ofrece `python` y `python --version` muestra una versión entre 3.10 y 3.14, puedes sustituir `py -3.14` por `python` en esta guía.

En macOS o Linux, abre **Terminal** y ejecuta `python3 --version`. Si necesitas instalar Python, usa el instalador de Python.org en macOS o el gestor de paquetes de tu distribución en Linux. En Debian y Ubuntu, instala también el paquete `python3-venv` si aparece un error sobre `ensurepip` al crear el entorno. Django 5.2 admite Python 3.10 a 3.14 con las actualizaciones correspondientes. [Compatibilidad oficial de Django](https://docs.djangoproject.com/en/5.2/faq/install/)

La terminal ejecuta los comandos que escribes. Copia una línea a la vez y pulsa **Enter**. Para editar el código puedes usar PyCharm o tu editor habitual.

## 2. Descarga el proyecto y entra en la carpeta

Si es tu primera descarga, puedes abrir el [repositorio del curso](https://github.com/ferss21/programacion1/tree/dev), elegir **Code → Download ZIP**, extraer el archivo y abrir la carpeta extraída en tu editor. Abre la terminal del editor en esa carpeta. Si prefieres Git, [instálalo](https://git-scm.com/install), comprueba `git --version` y ejecuta:

```text
git clone --branch dev https://github.com/ferss21/programacion1.git
cd programacion1
```

Si ya tienes el repositorio clonado, abre la terminal en su carpeta principal y actualiza tu copia:

```text
git switch dev
git pull --ff-only
```

Ahora entra en la carpeta de la práctica:

```text
cd semana_13_django
```

Ejecuta `dir` en PowerShell o `ls` en macOS/Linux. Debes ver `manage.py` y `requirements.txt`. Ejecuta los pasos siguientes desde esta carpeta.

## 3. Crea un entorno e instala Django

Django es un framework de Python que recibe peticiones web y ayuda a generar respuestas. `requirements.txt` indica qué versión instalar. El entorno virtual `.venv` guarda los paquetes de esta práctica por separado. Los comandos llaman al Python del entorno mediante su ruta completa, así que puedes usarlos directamente cada vez que abras una terminal.

**Windows (PowerShell)**

```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m django --version
.\.venv\Scripts\python.exe manage.py check
.\.venv\Scripts\python.exe manage.py test
```

**macOS o Linux**

```bash
python3 -m venv .venv
./.venv/bin/python -m pip install -r requirements.txt
./.venv/bin/python -m django --version
./.venv/bin/python manage.py check
./.venv/bin/python manage.py test
```

La instalación requiere internet. Busca una versión `5.2.x` de Django, el mensaje `System check identified no issues` y cinco pruebas que terminan con `OK`. `manage.py` es el archivo desde el que ejecutas las tareas de Django. El ejemplo ya trae sus datos en Python y está listo para abrirse con el siguiente comando.

## 4. Abre el sitio y comprueba los resultados

**Windows (PowerShell)**

```powershell
.\.venv\Scripts\python.exe manage.py runserver
```

**macOS o Linux**

```bash
./.venv/bin/python manage.py runserver
```

`runserver` inicia un servidor de desarrollo. `127.0.0.1` identifica tu computadora y `8000` es el puerto donde el servidor recibe las peticiones. Mantén esa terminal abierta y prueba estas direcciones:

| Dirección | Resultado esperado |
| --- | --- |
| [Portada](http://127.0.0.1:8000/) | **Clubes del colegio** y un enlace para ver los clubes. |
| [Lista de clubes](http://127.0.0.1:8000/clubes/) | Robótica, Lectura y Fotografía. |
| [Detalle de Robótica](http://127.0.0.1:8000/clubes/1/) | Robótica se reúne el **Lunes**. |
| [Club 999](http://127.0.0.1:8000/clubes/999/) | Error 404 porque ese club no existe. |

Pulsa `Ctrl+C` en la terminal para detener el servidor. Para practicar otro día, vuelve a `semana_13_django` y repite `runserver` con el Python de `.venv`.

## 5. Sigue una petición y haz tu primer cambio

1. Abre el detalle de Robótica. El navegador pide `/clubes/1/`. En `proyecto/urls.py`, busca `clubes/<int:club_id>/`. Django toma el número `1` de la dirección y se lo pasa a `detalle_club` como `club_id`.
2. Abre `proyecto/views.py`. Una **vista** es la función que recibe la petición y prepara la respuesta. `detalle_club` busca el ID en `CLUBES` y llama a `render` con `detalle.html` y el diccionario `{"club": club}`. Ese diccionario se llama **contexto**.
3. Abre `plantillas/detalle.html`. Una **plantilla** es un archivo HTML que puede mostrar datos del contexto. `{{ club.nombre }}` se reemplaza por `Robótica` antes de enviar el HTML al navegador.
4. En `proyecto/views.py`, agrega este diccionario dentro de `CLUBES`, debajo de Fotografía y antes del `]` de cierre:

   ```python
   {"id": 4, "nombre": "Música", "dia": "Jueves"},
   ```

5. Guarda el archivo y recarga la lista. Haz clic en **Música** y comprueba que `/clubes/4/` muestra **Jueves**. Cambia el día a `Martes`, guarda y verifica el resultado en la lista y en el detalle.

Antes de seguir, explica con tus palabras de dónde sale el `4`, qué archivo aporta el nombre del club y qué plantilla lo muestra. Continúa con la [actividad de clase](actividad_clase.md) para crear tu propia ruta, vista y plantilla.

## Si algo falla

| Lo que ves | Qué hacer |
| --- | --- |
| Windows abre Microsoft Store al escribir `python` | Prueba `py -3.14 --version` o instala Python desde el paso 1 y vuelve a abrir PowerShell. |
| `git` no se reconoce | Instala Git y vuelve a abrir la terminal, o descarga el ZIP del paso 2. |
| `can't open file ... manage.py` o falta `requirements.txt` | Usa `dir` o `ls` para comprobar que estás dentro de `semana_13_django`. |
| `No module named django` | Repite la instalación del paso 3 con el Python de `.venv`. |
| El puerto 8000 está ocupado | Agrega `8001` al final del comando `runserver` y abre `http://127.0.0.1:8001/`. |
| El navegador no conecta | Confirma que la terminal sigue ejecutando `runserver` y usa la dirección que muestra. |
| El cambio en Python no aparece | Guarda el archivo, revisa si la terminal muestra un error de sintaxis y recarga la página. |
