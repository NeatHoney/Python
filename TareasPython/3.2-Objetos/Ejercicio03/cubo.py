from cuerpo_geometrico import CuerpoGeometrico


class Cubo(CuerpoGeometrico):
    def __init__(self, lado: int = 1):
        self.lado = lado

    def __str__(self):
        return f"Cubo(Lado = {self.lado})"

    def volumen(self) -> int:
        return self.lado ** 3

    def superficie(self) -> int:
        return 6 * self.lado ** 2
