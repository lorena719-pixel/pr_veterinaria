import pytest
from bisiesto import es_bisiesto

@pytest.mark.parametrize(
    "anio, esperado",
    [
        (2020, True),
        (1900, False),
        (2024, True),
        (2023, False),
        (2100, False),
    ],
)
def test_es_bisiesto(anio, esperado):
    assert es_bisiesto(anio) == esperado
