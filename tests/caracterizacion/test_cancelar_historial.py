"""Caracterización de «cancelar», el historial y las rutas de consulta."""

import os
from datetime import datetime, timedelta

from sqlalchemy import create_engine, text

from tests.caracterizacion.conftest import dia_laborable, solicitud


def _insertar_cita_directa(inicio: datetime) -> int:
    """Inserta una cita saltándose la validación, para fijar el momento respecto a «ahora»."""
    motor = create_engine(os.environ["DATABASE_URL"])
    with motor.begin() as conn:
        cita_id = conn.execute(
            text(
                "INSERT INTO citas (profesional_id, paciente, telefono, especialidad,"
                " inicio, fin) VALUES (1, 'Paciente Directo', '+34600111222', 'cardiologia',"
                " :i, :f) RETURNING id"
            ),
            {"i": inicio, "f": inicio + timedelta(minutes=45)},
        ).scalar()
    motor.dispose()
    return cita_id


def test_cancelar_con_antelacion_devuelve_204_y_envia_el_sms(cliente, buzon_sms):
    inicio = dia_laborable(hora=10)
    cliente.post("/citas", json=solicitud(inicio=inicio.isoformat()))

    r = cliente.delete("/citas/1")

    assert r.status_code == 204
    assert r.content == b""
    sms = buzon_sms.mensajes()
    assert len(sms) == 2
    assert sms[1]["para"] == "34600111222@sms.reservasalud.test"
    assert sms[1]["asunto"] == "Cita cancelada"
    assert sms[1]["texto"] == (
        f"ReservaSalud: se ha cancelado su cita de dermatologia del {inicio:%d/%m/%Y} "
        "a las 10:00. Ref. 1"
    )


def test_cancelar_dos_veces_devuelve_409(cliente):
    cliente.post("/citas", json=solicitud())
    cliente.delete("/citas/1")

    r = cliente.delete("/citas/1")

    assert r.status_code == 409
    assert r.json() == {"detail": "La cita ya estaba cancelada"}


def test_cancelar_una_cita_inexistente_devuelve_404(cliente):
    r = cliente.delete("/citas/999")

    assert r.status_code == 404
    assert r.json() == {"detail": "La cita no existe"}


def test_una_cita_cancelada_libera_el_hueco(cliente):
    cuerpo = solicitud()
    cliente.post("/citas", json=cuerpo)
    cliente.post("/citas", json=cuerpo)
    cliente.delete("/citas/1")

    r = cliente.post("/citas", json=cuerpo)

    assert r.status_code == 201
    assert r.json()["profesional"] == "Dr. Pablo Santos"


def test_cancelar_con_menos_de_24_horas_devuelve_409(cliente):
    # Cita insertada a +2 h: la prueba no depende del día ni de la hora en que se ejecute.
    cita_id = _insertar_cita_directa(datetime.now() + timedelta(hours=2))

    r = cliente.delete(f"/citas/{cita_id}")

    assert r.status_code == 409
    assert r.json() == {"detail": "Solo se puede cancelar con 24 horas de antelación"}


def test_cancelar_una_cita_pasada_devuelve_409(cliente):
    cita_id = _insertar_cita_directa(datetime.now() - timedelta(hours=2))

    r = cliente.delete(f"/citas/{cita_id}")

    assert r.status_code == 409
    assert r.json() == {"detail": "La cita ya ha pasado"}


def test_el_historial_sale_ordenado_por_fecha_y_con_el_estado(cliente):
    tarde = dia_laborable(hora=11)
    pronto = dia_laborable(hora=9)
    cliente.post("/citas", json=solicitud(inicio=tarde.isoformat()))
    cliente.post("/citas", json=solicitud(inicio=pronto.isoformat()))
    cliente.delete("/citas/1")

    r = cliente.get("/pacientes/+34600111222/citas")

    assert r.status_code == 200
    assert r.json() == [
        {
            "id": 2,
            "profesional": "Dr. Pablo Santos",
            "especialidad": "dermatologia",
            "inicio": pronto.isoformat(),
            "fin": pronto.replace(minute=30).isoformat(),
            "estado": "activa",
        },
        {
            "id": 1,
            "profesional": "Dr. Pablo Santos",
            "especialidad": "dermatologia",
            "inicio": tarde.isoformat(),
            "fin": tarde.replace(minute=30).isoformat(),
            "estado": "cancelada",
        },
    ]


def test_un_paciente_sin_citas_recibe_una_lista_vacia(cliente):
    r = cliente.get("/pacientes/+34699999999/citas")

    assert r.status_code == 200
    assert r.json() == []


def test_el_historial_exige_el_telefono_tal_como_se_guardo(cliente):
    # COMPORTAMIENTO ACTUAL: la cita se guarda con «+»; sin él, el historial sale vacío.
    cliente.post("/citas", json=solicitud())

    assert cliente.get("/pacientes/34600111222/citas").json() == []
    assert len(cliente.get("/pacientes/+34600111222/citas").json()) == 1


def test_especialidades_devuelve_las_tres_con_su_duracion(cliente):
    r = cliente.get("/especialidades")

    assert r.status_code == 200
    assert r.json() == [
        {"especialidad": "cardiologia", "duracion_min": 45},
        {"especialidad": "dermatologia", "duracion_min": 30},
        {"especialidad": "medicina_general", "duracion_min": 30},
    ]


def test_salud_responde_ok(cliente):
    r = cliente.get("/salud")

    assert r.status_code == 200
    assert r.json() == {"estado": "ok"}
