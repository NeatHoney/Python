import math
from abc import ABC, abstractmethod


class CuerpoGeometrico(ABC):
    @abstractmethod
    def superficie(self):
        pass

    @abstractmethod
    def volumen(self):
        pass


class Cubo(CuerpoGeometrico):
    def __init__(self, lado: int = 1):
        self.lado = lado

    def __str__(self):
        return f"Cubo(Lado = {self.lado})"

    def volumen(self) -> int:
        return self.lado ** 3

    def superficie(self) -> int:
        return 6 * self.lado ** 2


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


# 1. Crea un cilindro de radio 2 y altura 4
cilindro = Cilindro(2, 4)

# 2. Crea un cubo de lado 3
cubo = Cubo(3)

# 3. Muestra la superficie y el volumen del cubo
print(cubo)
print("Superficie:", cubo.superficie())
print("Volumen:", cubo.volumen())

# 4. Muestra la superficie y el volumen del cilindro
print(cilindro)
print("Superficie:", round(cilindro.superficie(), 2))
print("Volumen:", round(cilindro.volumen(), 2))
