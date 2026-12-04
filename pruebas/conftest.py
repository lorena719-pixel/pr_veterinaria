from datetime import date, timedelta
import pytest

@pytest.fixture
def datos_cliente():
    return {
        "nombre": "Ana Ejemplo",
        "telefono": "3000000000",
        "correo": "ana@correo.example",
        "direccion": "Carrera 1 # 2-3",
        "consentimiento": "on",
    }

@pytest.fixture
def datos_cliente_incompletos(datos_cliente):
    return {**datos_cliente, "telefono": ""}

@pytest.fixture
def datos_cita():
    return {
        "mascota": "Luna",
        "servicio": "consulta",
        "fecha": (date.today() + timedelta(days=1)).isoformat(),
        "hora": "10:00",
    }

@pytest.fixture
def datos_cita_pasada(datos_cita):
    return {
        **datos_cita,
        "fecha": (date.today() - timedelta(days=1)).isoformat(),
    }