import pytest
from descuentos import aplicar_desc

def test_aplicar_desc():
    #vamos a probar precio y porcentaje
    precio = 100000
    porcentaje = 10

    #llamamos la funcion
    resultado = aplicar_desc(precio, porcentaje)

    #se comprueba si el resultado es el esperado
    assert resultado == 90000

def test_desc_25_porciento():
    assert aplicar_desc(80000, 25) == 60000

def test_precio_negativo():
    with pytest.raises(ValueError):
        aplicar_desc(-1, 10)

def test_porcentaje_negativo():
    with pytest.raises(ValueError):
        aplicar_desc(50000, 150)

def test_precio_cero():
    assert aplicar_desc(0,10) == 0

def test_precio_negativo_mensaje():
    with pytest.raises(ValueError, match="Lo siento, el precio no puede ser negativo."):
        aplicar_desc(-1, 10)