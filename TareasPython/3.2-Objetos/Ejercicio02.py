import math


class Punto:
    def __init__(self, coordenadaX: int = 0, coordenadaY: int = 0):
        if not -100 <= coordenadaX <= 100 or not -100 <= coordenadaY <= 100:
            raise ValueError("Las coordenadas deben estar entre -100 y 100")
        self.coordenadaX = coordenadaX
        self.coordenadaY = coordenadaY

    def __str__(self):
        return f"Punto({self.coordenadaX}, {self.coordenadaY})"

    def __eq__(self, otro):
        return self.coordenadaX == otro.coordenadaX and self.coordenadaY == otro.coordenadaY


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


# 1. Crea los puntos (3,4) y (3,-3)
p1 = Punto(3, 4)
p2 = Punto(3, -3)
print(p1, p2)

# 2. Crea un segmento que una ambos puntos
segmento = Segmento(p1, p2)
print(segmento)

# 3. Calcula la longitud del segmento
print("Longitud:", segmento.longitud())
