from unittest.mock import patch

from django.test import SimpleTestCase


class VistasClubesTest(SimpleTestCase):
    def test_portada_enlaza_al_listado(self):
        respuesta = self.client.get("/")
        self.assertContains(respuesta, "Clubes del colegio")
        self.assertContains(respuesta, 'href="/clubes/"')

    def test_listado_enlaza_al_detalle(self):
        respuesta = self.client.get("/clubes/")
        self.assertContains(respuesta, "Robótica")
        self.assertContains(respuesta, 'href="/clubes/1/"')

    def test_detalle_muestra_el_dia_del_club(self):
        respuesta = self.client.get("/clubes/1/")
        self.assertContains(respuesta, "Robótica")
        self.assertContains(respuesta, "Lunes")

    def test_club_inexistente_devuelve_404(self):
        respuesta = self.client.get("/clubes/999/")
        self.assertEqual(respuesta.status_code, 404)

    def test_listado_vacio_muestra_un_mensaje(self):
        with patch("proyecto.views.CLUBES", []):
            respuesta = self.client.get("/clubes/")

        self.assertContains(respuesta, "No hay clubes disponibles.")
