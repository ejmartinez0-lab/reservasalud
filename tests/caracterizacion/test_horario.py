"""Caracterización del horario: partición de equivalencia y valores límite."""

from datetime import timedelta

import pytest

from tests.caracterizacion.conftest import dia_laborable, solicitud


@pytest.mark.parametrize(
    ("hora", "minuto", "estado"),
    [(7, 45, 422), (8, 0, 201), (8, 15, 201), (19, 15, 201), (19, 30, 201), (19, 45, 422)],
    ids=["0745", "0800", "0815", "1915", "1930", "1945"],
)
def test_limites_del_horario(cliente, hora, minuto, estado):
    inicio = dia_laborable(hora=hora, minuto=minuto)

    r = cliente.post("/citas", json=solicitud(inicio=inicio.isoformat()))

    assert r.status_code == estado
    if estado == 422:
        assert r.json() == {"detail": "Fuera del horario de consulta"}


def test_un_minuto_que_no_es_multiplo_de_15_se_rechaza(cliente):
    r = cliente.post("/citas", json=solicitud(inicio=dia_laborable(hora=10, minuto=10).isoformat()))

    assert r.status_code == 422
    assert r.json() == {"detail": "Las citas empiezan cada 15 minutos"}


def test_la_regla_de_los_15_minutos_se_comprueba_antes_que_el_horario(cliente):
    r = cliente.post("/citas", json=solicitud(inicio=dia_laborable(hora=7, minuto=50).isoformat()))

    assert r.json() == {"detail": "Las citas empiezan cada 15 minutos"}


@pytest.mark.parametrize("sumar", [0, 1], ids=["sabado", "domingo"])
def test_la_consulta_no_abre_en_fin_de_semana(cliente, sumar):
    d = dia_laborable(dias_vista=14)
    inicio = d + timedelta(days=5 - d.weekday() + sumar)

    r = cliente.post("/citas", json=solicitud(inicio=inicio.isoformat()))

    assert r.status_code == 422
    assert r.json() == {"detail": "La consulta no abre en fin de semana"}


def test_una_cita_de_cardiologia_a_las_19_30_termina_a_las_20_15_y_se_acepta(cliente):
    # COMPORTAMIENTO ACTUAL: el límite se aplica solo al inicio, no al fin.
    inicio = dia_laborable(hora=19, minuto=30)

    r = cliente.post(
        "/citas", json=solicitud(especialidad="cardiologia", inicio=inicio.isoformat())
    )

    assert r.status_code == 201
    assert r.json()["fin"] == (inicio + timedelta(minutes=45)).isoformat()
