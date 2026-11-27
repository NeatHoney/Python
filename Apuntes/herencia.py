class Personaje:
    def __init__(self, nombre: str, vida: int, ataque : int):
        self.nombre = nombre
        self.vida = vida
        self.ataque = ataque


    def recibir_dano (self, cantidad : int):
        self.vida = max(0, self.vida - cantidad)


    def atacar (self, objetivo : Personaje):
        objetivo.recibir_dano(self.ataque)


    def __str__ (self):
        return f"Personaje[Nombre: {self.nombre} | Vida: {self.vida} | Ataque: {self.ataque}]"


class Guerrero(Personaje):
    def atacar(self, objetivo : Personaje):
        objetivo.recibir_dano(self.ataque * 2)


class Mago(Personaje):
    def __init__(self, nombre : str, vida : int, ataque : int, mana : int):
        super().__init__(nombre, vida, ataque)
        self.mana = mana

    def atacar (self, objetivo : Personaje):
        if self.mana >= 5:
            objetivo.recibir_dano(self.ataque + 10)
            self.mana = self.mana - 5
        else:
            objetivo.recibir_dano(self.ataque)
     
        
goku = Mago("Goku", 100, 20, 10)
vegeta = Guerrero("Vegeta", 70, 15)
print("Antes:", goku)
print("Antes:", vegeta)
vegeta.atacar(goku)
goku.atacar(vegeta)
print("Despues:", goku)
print("Despues:", vegeta)


