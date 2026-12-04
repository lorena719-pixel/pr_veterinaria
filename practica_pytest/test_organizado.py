import pytest
from descuentos import aplicar_desc

@pytest.mark.lento
def test_prueba_marcada_como_lenta():
    assert aplicar_desc(100, 50) == 50

@pytest.mark.skip(reason="la funcion de IVA aun no esta escrita")
def test_iva_pendiente():
    assert False

@pytest.mark.xfail(reason="El resultado esperado todavia no coincide con el redondeo")
def test_descuento_decimales():
    assert aplicar_desc(100, 33.333) == 66.66