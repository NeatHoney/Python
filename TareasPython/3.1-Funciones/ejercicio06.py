def cambiar_divisa(cantidad: float, origen: str, destino: str) -> float:
    # Pasamos a minúsculas para que dé igual "Euro", "EURO" o "euro"
    origen = origen.lower()
    destino = destino.lower()
    resultado = None

    # Si la divisa es la misma, no hay que convertir nada
    if origen == destino:
        return round(cantidad, 3)

    if origen == "euro":
        if destino == "dolar":
            resultado = cantidad * 1.09
        elif destino == "yen":
            resultado = cantidad * 163.38
    elif origen == "dolar":
        if destino == "euro":
            resultado = cantidad * 0.92
        elif destino == "yen":
            resultado = cantidad * 149.67
    elif origen == "yen":
        if destino == "euro":
            resultado = cantidad * 0.0061
        elif destino == "dolar":
            resultado = cantidad * 0.0067

    # Si ninguna condición se cumplió, alguna divisa no es válida
    if resultado is None:
        print("Divisa no válida")
        return None

    return round(resultado, 3)


print(cambiar_divisa(10, "euro", "dolar"))  # 10.9
print(cambiar_divisa(10, "EURO", "Yen"))    # 1633.8
print(cambiar_divisa(10, "libra", "euro"))  # Divisa no válida / None
