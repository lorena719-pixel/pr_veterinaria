import pytest

from notas import clasificar_nota


@pytest.mark.parametrize(
    "nota, esperado",
    [
        (4.9, "Suspenso"),
        (5.0, "Aprobado"),
        (6.9, "Aprobado"),
        (7.0, "Notable"),
        (8.9, "Notable"),
        (9.0, "Sobresaliente"),
        (10.0, "Sobresaliente"),
    ],
)
def test_clasificar_nota(nota, esperado):
    assert clasificar_nota(nota) == esperado


@pytest.mark.parametrize("nota", [-0.1, 10.1])
def test_nota_fuera_del_rango_es_rechazada(nota):
    with pytest.raises(ValueError):
        clasificar_nota(nota)