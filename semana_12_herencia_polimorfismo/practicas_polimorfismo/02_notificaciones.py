"""Practica resuelta 2: un mismo metodo usa distintos canales."""


class Notificacion:
    def __init__(self, destinatario, mensaje):
        self.destinatario = destinatario
        self.mensaje = mensaje

    def enviar(self):
        return "Notificacion para " + self.destinatario + ": " + self.mensaje


class Correo(Notificacion):
    def enviar(self):
        return "Correo enviado a " + self.destinatario + ": " + self.mensaje


class SMS(Notificacion):
    def enviar(self):
        return "SMS enviado a " + self.destinatario + ": " + self.mensaje


class MensajeApp(Notificacion):
    def enviar(self):
        return "Mensaje de app para " + self.destinatario + ": " + self.mensaje


notificaciones = [
    Correo("ana@ejemplo.com", "Tu cuenta esta lista"),
    SMS("6000-1234", "Tu codigo es 2468"),
    MensajeApp("Luis", "Tienes una nueva solicitud"),
]
for notificacion in notificaciones:
    print(notificacion.enviar())
