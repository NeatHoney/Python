import math

from cuerpo_geometrico import CuerpoGeometrico


class Cilindro(CuerpoGeometrico):
    def __init__(self, radio: int = 1, altura: int = 1):
        self.radio = radio
        self.altura = altura

    def __str__(self):
        return f"Cilindro(Radio = {self.radio}, Altura = {self.altura})"

    def volumen(self) -> float:
        return math.pi * self.radio ** 2 * self.altura

    def superficie(self) -> float:
        return 2 * math.pi * self.radio * (self.radio + self.altura)
