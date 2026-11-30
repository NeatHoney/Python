from tarjeta import Tarjeta


class TarjetaCredito(Tarjeta):
    def __init__(self, titular: str, limite_credito: int, saldo: int = 0, deuda_acumulada: int = 0):
        super().__init__(titular, saldo)   # titular y saldo los guarda Tarjeta
        self.deuda_acumulada = deuda_acumulada
        self.limite_credito = limite_credito

    def posponer_pago(self, cantidad: float):
        if self.deuda_acumulada + cantidad > self.limite_credito:
            raise ValueError(f"Se supera el límite de crédito ({self.limite_credito})")
        self.deuda_acumulada += cantidad

    def pagar_deudas(self):
        if self.saldo < self.deuda_acumulada:
            raise ValueError("No hay saldo suficiente para pagar las deudas")
        self.saldo -= self.deuda_acumulada
        self.deuda_acumulada = 0

    def __str__(self):
        return (f"TarjetaCredito(Titular = {self.titular}, Saldo = {self.saldo}, "
                f"Deuda = {self.deuda_acumulada}, Límite = {self.limite_credito})")
