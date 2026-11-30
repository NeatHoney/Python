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
