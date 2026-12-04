import pytest
from jarra import Jarra


# Casos felices
def test_llenar():
    # 1. Preparación
    jarra = Jarra(5)
    # 2. Acción
    jarra.llenar()
    # 3. Validación
    assert jarra.contenido == 5


def test_vaciar():
    jarra = Jarra(5, 3)
    jarra.vaciar()
    assert jarra.contenido == 0


def test_servir():
    jarra = Jarra(5, 3)
    jarra.servir(2)
    assert jarra.contenido == 1


def test_llenar_desde():
    origen = Jarra(10, 8)
    destino = Jarra(5, 1)
    destino.llenar_desde(origen)
    assert destino.contenido == 5
    assert origen.contenido == 4


def test_str():
    assert str(Jarra(5, 3)) == "Jarra(3/5)"


# Casos límite
def test_contenido_por_defecto():
    assert Jarra(5).contenido == 0


def test_contenido_mayor_que_capacidad():
    assert Jarra(5, 9).contenido == 5


def test_servir_todo():
    jarra = Jarra(5, 3)
    jarra.servir(3)
    assert jarra.contenido == 0


# Errores
def test_error_capacidad_cero():
    with pytest.raises(ValueError):
        Jarra(0)


def test_error_contenido_negativo():
    with pytest.raises(ValueError):
        Jarra(5, -1)


def test_error_servir_de_mas():
    with pytest.raises(ValueError):
        jarra = Jarra(5, 2)
        jarra.servir(3)

        