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


# Pruebas
tarjeta = Tarjeta("Ana")
tarjeta.recibir_ingreso(100)
tarjeta.pagar(30)
print(tarjeta)
try:
    tarjeta.pagar(500)
except ValueError as e:
    print("Error:", e)

credito = TarjetaCredito("Luis", limite_credito=300)
credito.posponer_pago(200)
print(credito)
try:
    credito.posponer_pago(150)
except ValueError as e:
    print("Error:", e)
try:
    credito.pagar_deudas()
except ValueError as e:
    print("Error:", e)
credito.recibir_ingreso(250)
credito.pagar_deudas()
print(credito)
