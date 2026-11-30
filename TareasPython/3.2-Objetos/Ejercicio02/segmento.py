import math

from punto import Punto


class Segmento:
    def __init__(self, puntoA: Punto = None, puntoB: Punto = None):
        # No se pone Punto(0,0) directamente como valor por defecto porque
        # ese objeto se compartiría entre todos los segmentos
        self.puntoA = puntoA if puntoA is not None else Punto(0, 0)
        self.puntoB = puntoB if puntoB is not None else Punto(1, 1)

    def __str__(self):
        return f"Segmento[{self.puntoA}, {self.puntoB}]"

    def longitud(self) -> float:
        dx = self.puntoB.coordenadaX - self.puntoA.coordenadaX
        dy = self.puntoB.coordenadaY - self.puntoA.coordenadaY
        return math.sqrt(dx ** 2 + dy ** 2)

    def __eq__(self, otro):
        return self.puntoA == otro.puntoA and self.puntoB == otro.puntoB
