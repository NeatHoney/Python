from cilindro import Cilindro
from cubo import Cubo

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
