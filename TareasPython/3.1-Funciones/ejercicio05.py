animales = [
["Lobo ibérico", "Mamífero", 2500],
["Lince ibérico", "Mamífero", 1668],
["Quebrantahuesos", "Ave", 2000],
["Oso pardo", "Mamífero", 500]
]


def comprobar_estado(nombre : str):
    animales = [
        ["Lobo ibérico", "Mamífero", 2500],
        ["Lince ibérico", "Mamífero", 1668],
        ["Quebrantahuesos", "Ave", 2000],
        ["Oso pardo", "Mamífero", 500]
    ]   

    for animal in animales:
        if animal[0] == nombre:
           if animal[2] == 0:
               return "Extinto"
        elif animal[2] > 0 and animal[2] <= 500:
               return "En peligro"






        