def sumatorio(num : int):
    if num < 0:
        return "Error: debe de ser positivo"
    else:
        suma = 0
        for i in range(0, num + 1):
            suma += i

        return suma
             

def factorial(num : int):
    if num < 1:
        return "Error: debe ser igual o mayor a 1"
    else:
        multi = 1
        for i in range(1, num + 1):
            multi = multi * i

        return multi


def aplicar_funcion(num : int, valor : str):
    if valor == "sumatorio":
        return sumatorio(num)
    elif valor == "factorial":
        return factorial(num)



print(aplicar_funcion(-3, "factorial"))


    

