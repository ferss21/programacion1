# Actividad de clase · Explora y modifica el sitio

Trabaja en pareja. Una persona hace el cambio y la otra predice qué se verá. Intercambien los roles después del primer ejercicio.

## 1. Completen un registro

- Abran la lista de clubes y consulten el detalle de Lectura. Anoten su URL.
- Agreguen un club de música a la lista `CLUBES` con `id` igual a `4` y día `Jueves`.
- Comprueben que se pueda llegar desde la portada hasta `/clubes/4/` usando los enlaces.
- Cambien el día a `Martes`. Predigan qué páginas reflejarán el cambio y recárguenlas.

## 2. Agreguen una página

1. Creen `plantillas/acerca.html` con un título y una frase que explique quién puede participar en los clubes. Pueden usar `inicio.html` como punto de partida.
2. En `views.py`, definan `acerca(request)` y devuelvan `render(request, "acerca.html")`.
3. En `urls.py`, agreguen `path("acerca/", views.acerca, name="acerca")` dentro de `urlpatterns`.
4. En `inicio.html`, enlacen la página usando `<a href="{% url 'acerca' %}">Acerca de los clubes</a>`.
5. Comprueben que el enlace funciona y agreguen un enlace para volver al inicio.

## 3. Expliquen el resultado

- ¿Qué recibe `detalle_club` cuando visitas `/clubes/4/`?
- ¿Por qué el día cambió en la lista y en el detalle con una sola edición?
- Visiten `/clubes/999/`. Señalen la línea que produce el 404 y expliquen por qué se ejecuta.

**Reto opcional.** Pasen `len(CLUBES)` en el contexto de la vista de lista y muestren el total en la plantilla. Agreguen otro club y verifiquen el nuevo total.
