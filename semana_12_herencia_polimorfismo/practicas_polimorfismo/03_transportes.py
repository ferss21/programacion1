"""Practica resuelta 3: cada transporte calcula su costo por kilometro."""


class Transporte:
    def __init__(self, nombre):
        self.nombre = nombre

    def calcular_costo(self, kilometros):
        return kilometros


class Autobus(Transporte):
    def calcular_costo(self, kilometros):
        return 0.50 + kilometros * 0.25


class Taxi(Transporte):
    def calcular_costo(self, kilometros):
        return 1.50 + kilometros * 0.80


class Bicicleta(Transporte):
    def calcular_costo(self, kilometros):
        return 0


transportes = [Autobus("Autobus"), Taxi("Taxi"), Bicicleta("Bicicleta")]
distancia = 8
for transporte in transportes:
    print(transporte.nombre, "para", distancia, "km: $", round(transporte.calcular_costo(distancia), 2))
