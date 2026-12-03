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