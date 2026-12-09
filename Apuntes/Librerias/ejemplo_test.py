import pytest
from libreria import *

# Casos que debemos comprobar:
# - Caso "feliz" = cuando la función según lo esperado, un caso normal
# - Casos límite = cuando la función funciona pero está al borde de fallar
# - Errores = que se lanzan los errores adecuados


# Sumatorio
def test_sumatorio_de_0():
    entrada = 0
    resultado_esperado = 0
    resultado_obtenido = sumatorio(0)
    assert resultado_obtenido == resultado_esperado


@pytest.mark.parametrize("entrada, salida", [
    (1,1),
    (4, 10),
    (10, 55),
    (50, 1275)
])
def test_sumatorio_parametrizado(entrada, salida):
    assert sumatorio(entrada) == salida


def test_sumatorio_1():
    # 1. Preparación
    entrada = 3
    resultado_esperado = 6
    # 2. Acción
    resultado_obtenido = sumatorio(entrada)
    # 3. Validación
    assert resultado_obtenido == resultado_esperado


def test_sumatorio_error_menor_que_cero():
    with pytest.raises(ValueError):
        sumatorio(-1)

def test_sumatorio_error_tipo():
    with pytest.raises(TypeError):
        sumatorio("hola")



# Factorial
def test_factorial_de_0():
    entrada = 0
    resultado_esperado = 1
    resultado_obtenido = factorial(entrada)
    assert resultado_obtenido == resultado_esperado


def test_factorial_1():
    # 1. Preparación
    entrada = 3
    resultado_esperado = 6
    # 2. Acción
    resultado_obtenido = factorial(entrada)
    # 3. Validación
    assert resultado_obtenido == resultado_esperado


def test_factorial_error_menor_que_cero():
    with pytest.raises(ValueError):
        factorial(-1)


def test_factorial_error_no_entero():
    with pytest.raises(TypeError):
        factorial(2.5)


def test_factorial_error_booleano():
    with pytest.raises(TypeError):
        factorial(True)

