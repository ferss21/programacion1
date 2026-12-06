# Manual de ejecución · Django en tu computadora

## 1. Abre el repositorio

Si ya lo tienes, abre la carpeta `programacion1` en tu editor y actualiza tu copia desde la rama `dev`. Si vas a descargarlo por primera vez, ejecuta en una terminal:

```text
git clone --branch dev https://github.com/ferss21/programacion1.git
cd programacion1
```

Desde esa carpeta, entra a la semana 13. Los demás comandos se ejecutan desde aquí, donde está `manage.py`.

```text
cd semana_13_django
```

## 2. Verifica Python y crea un entorno virtual

Usa Python 3.10 a 3.14. El entorno virtual `.venv` guarda los paquetes de este proyecto por separado. [Compatibilidad de Django 5.2](https://docs.djangoproject.com/en/5.2/faq/install/)

**Windows (PowerShell)**

```powershell
python --version
python -m venv .venv
```

Si Windows reconoce `py` en lugar de `python`, usa `py` en estos dos comandos.

**macOS o Linux**

```bash
python3 --version
python3 -m venv .venv
```

## 3. Instala Django y revisa el proyecto

Escribe una línea a la vez. La primera instalación necesita internet. Los comandos usan directamente el ejecutable del entorno virtual.

**Windows (PowerShell)**

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe manage.py check
.\.venv\Scripts\python.exe manage.py test
```

**macOS o Linux**

```bash
./.venv/bin/python -m pip install -r requirements.txt
./.venv/bin/python manage.py check
./.venv/bin/python manage.py test
```

La comprobación debe mostrar `System check identified no issues` y las pruebas deben terminar con `OK`. El proyecto funciona con los datos de ejemplo de `views.py).

## 4. Inicia el servidor y abre la página

**Windows (PowerShell)**

```powershell
.\.venv\Scripts\python.exe manage.py runserver
```

**macOS o Linux**

```bash
./.venv/bin/python manage.py runserver
```

1. Deja la terminal abierta y abre [127.0.0.1:8000](http://127.0.0.1:8000/) en el navegador. Verás **Clubes del colegio**.
2. Haz clic en **Ver clubes** y luego en **Robótica**. El detalle debe mostrar **Lunes**.
3. Abre [127.0.0.1:8000/clubes/999/](http://127.0.0.1:8000/clubes/999/). Verás un 404 porque el club 999 no existe.
4. Para detener el servidor, pulsa `Ctrl+C` en la terminal. Para volver a abrirlo otro día, entra a esta carpeta y repite el comando de este paso.

## Si algo falla

| Lo que ves | Qué revisar |
| --- | --- |
| `No module named django` | Repite la instalación del paso 3 con el ejecutable de `.venv`. |
| `can't open file ... manage.py` | Entra en `semana_13_django` y ejecuta el comando ahí. |
| El puerto 8000 está ocupado | Agrega `8001` al final de `runserver` y abre `http://127.0.0.1:8001/`. |
| El navegador no conecta | Confirma que la terminal sigue ejecutando el servidor y revisa el puerto que muestra. |
| Una dirección devuelve 404 | Comprueba la barra final de la ruta y que el ID del club exista. |

Ya puedes seguir con la [guía de la clase](README.md) y la [actividad guiada](actividad_clase.md).
