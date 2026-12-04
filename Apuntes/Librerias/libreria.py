def sumatorio(n : int) -> int:
    if not isinstance(n, int) or isinstance(n, bool):
        raise TypeError("Solo se aceptan enteros")
    if n < 0:
        raise ValueError("El número debe ser igual o superio a cero")
    sumatorio = 0
    for i in range(1, n+1):
        sumatorio += i
    return sumatorio


def factorial(n : int) -> int:
    if not isinstance(n, int) or isinstance(n, bool):
        raise TypeError("Solo se aceptan enteros")
    if n < 0:
        raise ValueError("El número deber ser igual o superior a cero")
    resultado = 1
    for i in range(1, n+1):
        resultado *= i
    return resultado


