import pytest
from validaciones import correo_valido, celular_valido

@pytest.mark.parametrize(
    "correo, esperado",
    [
        ("lore@correo.com", True),
        ("lorenaa@@coreo.com", False),
        ("lorengl@correo.com", True),
        ("lore@correo", False),
        ("lore@correo.", False),
        ("lore@.com", False),
        ("lorengm@@.com", False),
    ]
)
def test_correo_valido(correo, esperado):
    assert correo_valido(correo) == esperado

@pytest.mark.parametrize(
    "celular, esperado",
    [
        ("3217642706", True),
        ("500123456", False),
        ("31145876", False),
        ("2335247815", False),
        ("3504871254", True),
        ("3154093814", True),
    ]
)
def test_celular_valido(celular, esperado):
    assert celular_valido(celular) == esperado