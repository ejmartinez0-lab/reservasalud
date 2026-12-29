"""Caracterización de «reservar» (Parte E): fija lo que el sistema HACE hoy."""

from datetime import datetime, timedelta

import pytest

from tests.caracterizacion.conftest import dia_laborable, solicitud


def test_cardiologia_dura_45_minutos_y_se_asigna_a_la_primera_profesional(cliente):
    inicio = dia_laborable(hora=9)

    r = cliente.post(
        "/citas", json=solicitud(especialidad="cardiologia", inicio=inicio.isoformat())
    )

    assert r.status_code == 201
    assert r.json() == {
        "id": 1,
        "profesional": "Dra. Lucía Ferrer",
        "especialidad": "cardiologia",
        "inicio": inicio.isoformat(),
        "fin": inicio.replace(minute=45).isoformat(),
    }


def test_si_la_hora_esta_ocupada_se_asigna_el_siguiente_profesional(cliente):
    cuerpo = solicitud(especialidad="cardiologia", inicio=dia_laborable(hora=9).isoformat())

    nombres = [cliente.post("/citas", json=cuerpo).json()["profesional"] for _ in range(3)]

    assert nombres == ["Dra. Lucía Ferrer", "Dr. Andrés Molina", "Dra. Carmen Ibáñez"]


def test_con_todos_los_profesionales_ocupados_responde_409_sin_enviar_sms(cliente, buzon_sms):
    cuerpo = solicitud(especialidad="dermatologia")

    assert cliente.post("/citas", json=cuerpo).status_code == 201
    assert cliente.post("/citas", json=cuerpo).status_code == 201
    r = cliente.post("/citas", json=cuerpo)

    assert r.status_code == 409
    assert r.json() == {"detail": "No hay profesionales libres"}
    assert len(buzon_sms.mensajes()) == 2


def test_el_telefono_con_espacios_se_normaliza(cliente, buzon_sms):
    r = cliente.post("/citas", json=solicitud(telefono="+34 600 111 222"))

    assert r.status_code == 201
    assert buzon_sms.mensajes()[0]["para"] == "34600111222@sms.reservasalud.test"
    assert cliente.get("/pacientes/+34600111222/citas").json()[0]["id"] == 1


def test_texto_exacto_del_sms_de_confirmacion(cliente, buzon_sms):
    inicio = dia_laborable(hora=10)

    cliente.post("/citas", json=solicitud(inicio=inicio.isoformat()))

    sms = buzon_sms.mensajes()
    assert len(sms) == 1
    assert sms[0]["asunto"] == "Cita confirmada"
    assert sms[0]["texto"] == (
        f"ReservaSalud: cita de dermatologia el {inicio:%d/%m/%Y} a las 10:00 "
        "con Dr. Pablo Santos. Ref. 1"
    )


@pytest.mark.parametrize(
    ("cambios", "detalle"),
    [
        pytest.param({"especialidad": "pediatria"}, "Especialidad desconocida", id="especialidad"),
        pytest.param({"paciente": ""}, "Faltan datos del paciente", id="paciente-vacio"),
        pytest.param({"telefono": "12345"}, "Teléfono no válido", id="telefono-corto"),
        pytest.param({"telefono": "600-111-222"}, "Teléfono no válido", id="telefono-guiones"),
        pytest.param({"inicio": "mañana por la tarde"}, "Fecha no válida", id="fecha-ilegible"),
        pytest.param(
            {"inicio": (datetime.now() - timedelta(days=1)).isoformat()},
            "No se puede reservar en el pasado",
            id="fecha-pasada",
        ),
    ],
)
def test_datos_no_validos_devuelven_422_sin_enviar_sms(cliente, buzon_sms, cambios, detalle):
    r = cliente.post("/citas", json=solicitud(**cambios))

    assert r.status_code == 422
    assert r.json() == {"detail": detalle}
    assert buzon_sms.mensajes() == []


def test_cardiologia_10_00_y_10_15_van_a_la_misma_profesional(cliente):
    # COMPORTAMIENTO ACTUAL, PROBABLE ERROR: reservar solo comprueba que el inicio sea
    # idéntico (inicio = :i), no que las franjas se solapen. Una cita de 45 minutos
    # a las 10:00 no bloquea las 10:15. Se fija tal cual y se registra en un Issue.
    base = dia_laborable(hora=10)

    primera = cliente.post(
        "/citas", json=solicitud(especialidad="cardiologia", inicio=base.isoformat())
    )
    segunda = cliente.post(
        "/citas",
        json=solicitud(especialidad="cardiologia", inicio=base.replace(minute=15).isoformat()),
    )

    assert primera.json()["profesional"] == "Dra. Lucía Ferrer"
    assert segunda.json()["profesional"] == "Dra. Lucía Ferrer"
