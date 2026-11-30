class Jarra:
    def __init__(self, capacidad: int, contenido: int = 0):
        if capacidad <= 0:
            raise ValueError("La capacidad debe ser mayor que cero")
        if contenido < 0:
            raise ValueError("El contenido no puede ser negativo")
        if contenido > capacidad:
            contenido = capacidad
        self.capacidad = capacidad
        self.contenido = contenido

    def llenar(self):
        self.contenido = self.capacidad

    def vaciar(self):
        self.contenido = 0

    def servir(self, cantidad: int):
        if cantidad > self.contenido:
            raise ValueError(f"No hay suficiente contenido (hay {self.contenido})")
        self.contenido -= cantidad

    def llenar_desde(self, otra: "Jarra"):
        cantidad = min(self.capacidad - self.contenido, otra.contenido)
        otra.contenido -= cantidad
        self.contenido += cantidad

    def __str__(self):
        return f"Jarra({self.contenido}/{self.capacidad})"
