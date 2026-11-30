from jarra import Jarra

# 1. Crea dos jarras, ambas vacías y con 500 y 1000 de capacidad
jarra1 = Jarra(500)
jarra2 = Jarra(1000)
print("1.", jarra1, jarra2)

# 2. Llena ambas jarras
jarra1.llenar()
jarra2.llenar()
print("2.", jarra1, jarra2)

# 3. Vacía la segunda jarra
jarra2.vaciar()
print("3.", jarra1, jarra2)

# 4. Sirve 200 de la primera jarra
jarra1.servir(200)
print("4.", jarra1, jarra2)

# 5. Llena la segunda jarra desde la primera
jarra2.llenar_desde(jarra1)
print("5.", jarra1, jarra2)
