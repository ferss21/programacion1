from django.http import Http404
from django.shortcuts import render

# Cada diccionario guarda la información de un club.
CLUBES = [
    {"id": 1, "nombre": "Robótica", "dia": "Lunes"},
    {"id": 2, "nombre": "Lectura", "dia": "Miércoles"},
    {"id": 3, "nombre": "Fotografía", "dia": "Viernes"},
]


def inicio(request):
    return render(request, "inicio.html")


def lista_clubes(request):
    contexto = {"clubes": CLUBES}
    return render(request, "clubes.html", contexto)


def detalle_club(request, club_id):
    for club in CLUBES:
        if club["id"] == club_id:
            return render(request, "detalle.html", {"club": club})

    raise Http404("No encontramos un club con ese número.")
