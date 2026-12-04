import pytest

from iva import calcular_iva


def test_iva_del_19_por_ciento_por_defecto():
    assert calcular_iva(100000) == 19000


def test_iva_con_tarifa_del_5_por_ciento():
    assert calcular_iva(100000, 0.05) == 5000


def test_iva_de_valor_negativo_es_rechazado():
    with pytest.raises(ValueError):
        calcular_iva(-100)