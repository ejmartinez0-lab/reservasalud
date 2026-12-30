"""Reglas de validación del dominio: funciones puras, sin dobles."""

from datetime import datetime

import pytest

from citas_api.dominio.errores import ErrorValidacion
from citas_api.dominio.reglas import validar_solicitud

AHORA = datetime(2030, 1, 7, 9, 0)


def base(**cambios) -> dict:
    d = {
        "paciente": "P",
        "telefono": "+34600111222",
        "especialidad": "cardiologia",
        "inicio": datetime(2030, 1, 8, 10, 0).isoformat(),
    }
    d.update(cambios)
    return d


def test_cardiologia_dura_45_minutos():
    s = validar_solicitud(base(), AHORA)

    assert (s.fin - s.inicio).seconds == 45 * 60


@pytest.mark.parametrize(
    ("cambios", "mensaje"),
    [
        ({"especialidad": "podologia"}, "Especialidad desconocida"),
        ({"paciente": ""}, "Faltan datos del paciente"),
        ({"telefono": "12345"}, "Teléfono no válido"),
        ({"inicio": "mañana"}, "Fecha no válida"),
    ],
)
def test_rechaza_datos_invalidos(cambios, mensaje):
    with pytest.raises(ErrorValidacion, match=mensaje):
        validar_solicitud(base(**cambios), AHORA)


def test_telefono_se_normaliza_sin_espacios():
    assert validar_solicitud(base(telefono="+34 600 111 222"), AHORA).telefono == "+34600111222"
