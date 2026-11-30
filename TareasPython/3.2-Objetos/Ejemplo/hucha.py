# ============================================================
#  EJEMPLO: clase Hucha (una hucha donde guardas monedas)
# ============================================================

class Hucha:
    """Una hucha con un límite de dinero que puede guardar."""

    # ---------- CONSTRUCTOR ----------
    # __init__ se ejecuta automáticamente al crear el objeto: Hucha(100)
    # 'self' es el propio objeto que se está creando.
    # 'dinero=0' significa que si no lo pasas, vale 0 (valor por defecto).
    def __init__(self, limite: int, dinero: int = 0):
        # Validaciones: si algo está mal, lanzamos una excepción con 'raise'
        if limite <= 0:
            raise ValueError("El límite debe ser mayor que cero")
        if dinero < 0:
            raise ValueError("El dinero no puede ser negativo")

        # Si el dinero supera el límite, lo recortamos (no es error)
        if dinero > limite:
            dinero = limite

        # Guardamos los ATRIBUTOS en el objeto con self.nombre
        self.limite = limite
        self.dinero = dinero

    # ---------- MÉTODOS ----------
    # Un método es una función dentro de la clase. Siempre recibe 'self'.

    def romper(self):
        """Saca todo el dinero: la hucha queda a 0."""
        self.dinero = 0

    def meter(self, cantidad: int):
        """Mete dinero. Si no cabe todo, se guarda solo lo que quepa."""
        if cantidad < 0:
            raise ValueError("No puedes meter una cantidad negativa")
        self.dinero = min(self.dinero + cantidad, self.limite)

    def sacar(self, cantidad: int):
        """Saca una cantidad. Si no hay suficiente, lanza excepción."""
        if cantidad > self.dinero:
            raise ValueError(f"No hay suficiente dinero (hay {self.dinero})")
        self.dinero -= cantidad

    def juntar_con(self, otra: "Hucha"):
        """Pasa dinero de OTRA hucha a esta (un objeto recibe a otro objeto).
        Se pasa hasta que esta se llene o la otra se quede vacía."""
        hueco = self.limite - self.dinero          # lo que cabe en esta
        a_pasar = min(hueco, otra.dinero)          # lo que realmente se puede pasar
        otra.dinero -= a_pasar
        self.dinero += a_pasar

    # __str__ define qué se ve al hacer print(objeto)
    def __str__(self):
        return f"Hucha({self.dinero}/{self.limite} €)"
