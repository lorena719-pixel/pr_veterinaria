import pytest
from django.urls import reverse
from app_mascotas.models import Cita

@pytest.mark.django_db
def test_cita_valida_crea_solicitud(client, datos_cita):
    respuesta = client.post(reverse("mascotas:citas"), datos_cita)

    assert respuesta.status_code == 302

    cita = Cita.objects.get()
    assert cita.mascota == "Luna"
    assert cita.servicio == "consulta"

@pytest.mark.django_db
def test_cita_con_fecha_pasada_es_rechazada(client, datos_cita_pasada):
    respuesta = client.post(
        reverse("mascotas:citas"),
        datos_cita_pasada,
    )

    assert respuesta.status_code == 200
    assert Cita.objects.count() == 0
    assert b"fecha de hoy en adelante" in respuesta.content

@pytest.mark.django_db
def test_cita_incompleta_no_se_guarda(client, datos_cita):
    datos = {**datos_cita, "hora": ""}
    respuesta = client.post(reverse("mascotas:citas"), datos)

    assert respuesta.status_code == 200
    assert Cita.objects.count() == 0
    assert b"Completa todos los datos" in respuesta.content

@pytest.mark.parametrize("campo", ["mascota", "servicio"])
@pytest.mark.django_db
def test_cita_sin_dato_obligatorio_no_se_guarda(client, datos_cita, campo):
    datos = {**datos_cita, campo: ""}
    respuesta = client.post(reverse("mascotas:citas"), datos)

    assert respuesta.status_code == 200
    assert Cita.objects.count() == 0