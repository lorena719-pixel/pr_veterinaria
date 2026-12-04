import pytest

from clasificar_nota_cuaderno import clasificar_nota


@pytest.mark.parametrize(
    "nota, esperado",
    [
        (2.9, "No aprobado"),
        (3.0, "Aprobado"),
        (3.1, "Aprobado"),
    ],
)
def test_clasificar_nota(nota, esperado):
    assert clasificar_nota(nota) == esperado