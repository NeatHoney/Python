# ============================================================
#  Usar la clase Hucha desde OTRO fichero
# ============================================================
from hucha import Hucha   # nombre_fichero (sin .py)  ->  nombre_clase

# 1. Crear objetos (llama al __init__)
cerdito = Hucha(50)          # dinero = 0 por defecto
lata = Hucha(100, 30)        # empieza con 30
print("Inicio:", cerdito, lata)

# 2. Llamar a métodos: objeto.metodo(...)
cerdito.meter(40)
print("Meto 40 en cerdito:", cerdito)

# 3. Leer un atributo directamente
print("Dinero de la lata:", lata.dinero)

# 4. Un método que usa otro objeto
cerdito.juntar_con(lata)     # caben 10 más en cerdito
print("Junto lata en cerdito:", cerdito, lata)

# 5. Capturar una excepción con try/except
try:
    lata.sacar(500)
except ValueError as e:
    print("Error:", e)

try:
    Hucha(0)                 # límite inválido -> excepción en el constructor
except ValueError as e:
    print("Error:", e)

cerdito.romper()
print("Rompo cerdito:", cerdito)
