import pytest
from django.urls import reverse


@pytest.mark.parametrize(
    "nombre_ruta",
    [
        "inicio",
        "clientes:veterinarios",
        "clientes:registro",
        "mascotas:adopcion",
        "mascotas:citas",
    ],
)
def test_pagina_publica_carga(client, nombre_ruta):
    respuesta = client.get(reverse(nombre_ruta))

    assert respuesta.status_code == 200