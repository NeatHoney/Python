animales = [
["Lobo ibérico", "Mamífero", 2500],
["Lince ibérico", "Mamífero", 1668],
["Quebrantahuesos", "Ave", 2000],
["Oso pardo", "Mamífero", 500]
]


def comprobar_estado(nombre : str):
    for animal in animales:
        if animal[0].lower() == nombre.lower():
             ejemplares = animal[2]
             if ejemplares == 0:
               return "Extinto"
             elif ejemplares <= 500:
               return "En peligro crítico"
             elif ejemplares <= 2000:
               return "En peligro"
             else:
               return "Amenazado"
    raise ValueError(f"La especie '{nombre}' no está en la lista")
        



print(comprobar_estado("LOBO IBÉRICO"))
print(comprobar_estado("oso pardo"))
print(comprobar_estado("Quebrantahuesos"))


        