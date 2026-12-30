"""La capa HTTP traduce los errores de dominio a 404, 409 y 422, sin Docker."""

from datetime import datetime

import pytest
from fastapi.testclient import TestClient

from citas_api.api.app import crear_app
from citas_api.aplicacion.servicio import ServicioCitas
from tests.unit.dobles import NotificadorEspia, RelojFijo, RepositorioEnMemoria

AHORA = datetime(2030, 1, 7, 9, 0)


def cuerpo(**cambios) -> dict:
    base = {
        "paciente": "Paciente Prueba",
        "telefono": "+34600111222",
        "especialidad": "dermatologia",
        "inicio": datetime(2030, 1, 8, 10, 0).isoformat(),
    }
    base.update(cambios)
    return base


@pytest.fixture
def cliente():
    repo = RepositorioEnMemoria({"dermatologia": ["Dr. C"]})
    servicio = ServicioCitas(repo, NotificadorEspia(), RelojFijo(AHORA))
    return TestClient(crear_app(servicio))


def test_reservar_devuelve_201(cliente):
    r = cliente.post("/citas", json=cuerpo())

    assert r.status_code == 201
    assert r.json()["profesional"] == "Dr. C"


def test_datos_no_validos_devuelven_422(cliente):
    r = cliente.post("/citas", json=cuerpo(especialidad="podologia"))

    assert r.status_code == 422
    assert r.json() == {"detail": "Especialidad desconocida"}


def test_sin_profesionales_libres_devuelve_409(cliente):
    cliente.post("/citas", json=cuerpo())

    r = cliente.post("/citas", json=cuerpo())

    assert r.status_code == 409
    assert r.json() == {"detail": "No hay profesionales libres"}


def test_cancelar_cita_inexistente_devuelve_404(cliente):
    r = cliente.delete("/citas/99")

    assert r.status_code == 404
    assert r.json() == {"detail": "La cita no existe"}
