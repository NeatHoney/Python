class Tarjeta:
    def __init__(self, titular: str, saldo: int = 0):
        self.titular = titular
        self.saldo = saldo

    def pagar(self, cantidad: float):
        if self.saldo - cantidad < 0:
            raise ValueError(f"Saldo insuficiente (saldo: {self.saldo})")
        self.saldo -= cantidad

    def recibir_ingreso(self, cantidad: float):
        self.saldo += cantidad

    def __str__(self):
        return f"Tarjeta(Titular = {self.titular}, Saldo = {self.saldo})"
