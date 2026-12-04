import pytest
from django.urls import reverse
from app_clientes.models import Cliente

@pytest.mark.django_db
def test_registro_valido_crea_cliente(client, datos_cliente):
    respuesta = client.post(reverse("clientes:registro"), datos_cliente)

    assert respuesta.status_code == 302
    assert Cliente.objects.filter(correo="ana@correo.example").exists()

@pytest.mark.django_db
def test_registro_incompleto_no_crea_cliente(client, datos_cliente_incompletos):
    respuesta = client.post(
        reverse("clientes:registro"),
        datos_cliente_incompletos,
    )

    assert respuesta.status_code == 200
    assert Cliente.objects.count() == 0
    assert b"Completa todos los campos" in respuesta.content

@pytest.mark.django_db
def test_registro_sin_consentimiento_no_crea_cliente(client, datos_cliente):
    datos = {**datos_cliente, "consentimiento": ""}
    respuesta = client.post(reverse("clientes:registro"), datos)

    assert respuesta.status_code == 200
    assert Cliente.objects.count() == 0
    assert b"consentimiento" in respuesta.content.lower()

@pytest.mark.django_db
def test_correo_duplicado_no_crea_otro_cliente(client, datos_cliente):
    Cliente.objects.create(
        nombre=datos_cliente["nombre"],
        telefono=datos_cliente["telefono"],
        correo=datos_cliente["correo"],
        direccion=datos_cliente["direccion"],
    )

    respuesta = client.post(reverse("clientes:registro"), datos_cliente)

    assert respuesta.status_code == 200
    assert Cliente.objects.count() == 1
    assert b"Ya existe un registro" in respuesta.content
    
@pytest.mark.django_db
def test_registro_sin_nombre_no_crea_cliente(client, datos_cliente):
    datos = {**datos_cliente, "nombre": ""}
    respuesta = client.post(reverse("clientes:registro"), datos)

    assert respuesta.status_code == 200
    assert Cliente.objects.count() == 0