"""Practica resuelta 5: cada solicitud genera un resumen propio."""


class Solicitud:
    def __init__(self, numero, titulo):
        self.numero = numero
        self.titulo = titulo

    def resumen(self):
        return f"Solicitud #{self.numero}: {self.titulo}"


class SolicitudTecnica(Solicitud):
    def __init__(self, numero, titulo, equipo):
        super().__init__(numero, titulo)
        self.equipo = equipo

    def resumen(self):
        return super().resumen() + " | Equipo: " + self.equipo


class SolicitudAcademica(Solicitud):
    def __init__(self, numero, titulo, curso):
        super().__init__(numero, titulo)
        self.curso = curso

    def resumen(self):
        return super().resumen() + " | Curso: " + self.curso


solicitudes = [
    Solicitud(1, "Consulta general"),
    SolicitudTecnica(2, "No enciende", "Laptop"),
    SolicitudAcademica(3, "Revisar nota", "Programacion I"),
]
for solicitud in solicitudes:
    print(solicitud.resumen())
