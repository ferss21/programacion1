# Semana 13 · Tu primera página con Django

Vas a abrir un sitio de clubes del colegio, seguir el camino de una URL hasta el HTML y personalizar los datos con Python. El ejemplo usa una lista de diccionarios en memoria. Los cambios que hagas en el archivo de Python se guardan al editarlo. La página solo muestra esos datos.

## 1. Pon en marcha el sitio

Sigue el [manual de ejecución paso a paso](manual_ejecucion.md). Al terminar, verifica que puedes abrir la portada, ver la lista y entrar al detalle de Robótica.

## 2. Sigue una petición

El navegador pide una página al servidor. Django lee la ruta de la petición, llama a una función de Python y devuelve una respuesta. En este ejemplo, esa respuesta es HTML.

```text
Navegador → ruta en urls.py → función en views.py → plantilla HTML → navegador
```

| Abre esta ruta | Django llama a | Resultado |
| --- | --- | --- |
| `/` | `inicio` | Portada con un enlace |
| `/clubes/` | `lista_clubes` | Lista de clubes y días |
| `/clubes/1/` | `detalle_club` con `club_id=1` | Robótica y su día de reunión |
| `/clubes/999/` | `detalle_club` con `club_id=999` | Respuesta 404 porque ese club no existe |

1. En [urls.py](proyecto/urls.py), `path("clubes/<int:club_id>/", ...)` captura un número de la URL y se lo pasa a la vista como entero. El nombre de la ruta permite que las plantillas generen enlaces con `{% url ... %}`.
2. En [views.py](proyecto/views.py), una **vista** es una función que recibe la petición. `lista_clubes` llama a `render` con una plantilla y un **contexto**, que es el diccionario de datos disponibles para esa plantilla.
3. En [clubes.html](plantillas/clubes.html), `{% for club in clubes %}` recorre la lista del contexto. `{{ club.nombre }}` muestra el valor de la clave que en Python se escribiría `club["nombre"]`. Django genera el HTML antes de enviarlo al navegador.

[Documentación de Django sobre rutas, vistas y plantillas](https://docs.djangoproject.com/en/5.2/intro/tutorial03/)

## 3. Haz tu primer cambio

En la lista `CLUBES` de `views.py`, agrega un diccionario con un ID distinto, un nombre y un día. Guarda y recarga `/clubes/`. El nuevo club debe aparecer y su enlace debe mostrar el detalle. Puedes cambiar también el título de [inicio.html](plantillas/inicio.html), guardar y volver a abrir la portada.

Continúa con la [actividad guiada](actividad_clase.md).
