from punto import Punto
from segmento import Segmento

# 1. Crea los puntos (3,4) y (3,-3)
p1 = Punto(3, 4)
p2 = Punto(3, -3)
print(p1, p2)

# 2. Crea un segmento que una ambos puntos
segmento = Segmento(p1, p2)
print(segmento)

# 3. Calcula la longitud del segmento
print("Longitud:", segmento.longitud())
