"""Practica resuelta 4: distintas figuras comparten calcular_area()."""


class Figura:
    def calcular_area(self):
        return 0


class Rectangulo(Figura):
    def __init__(self, ancho, alto):
        self.ancho = ancho
        self.alto = alto

    def calcular_area(self):
        return self.ancho * self.alto


class Cuadrado(Rectangulo):
    def __init__(self, lado):
        super().__init__(lado, lado)


class Triangulo(Figura):
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura

    def calcular_area(self):
        return self.base * self.altura / 2


figuras = [Rectangulo(4, 3), Cuadrado(5), Triangulo(6, 2)]
for figura in figuras:
    print("Area:", figura.calcular_area())
