from django.urls import path

from . import views

urlpatterns = [
    path("", views.inicio, name="inicio"),
    path("clubes/", views.lista_clubes, name="clubes"),
    path("clubes/<int:club_id>/", views.detalle_club, name="detalle_club"),
]
