from tarjeta import Tarjeta
from tarjeta_credito import TarjetaCredito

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
