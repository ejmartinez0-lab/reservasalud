"""Pruebas unitarias de los casos de uso: rápidas, sin Docker y deterministas."""

from datetime import datetime, timedelta

import pytest

from citas_api.aplicacion.servicio import ServicioCitas
from citas_api.dominio.errores import Conflicto, ErrorValidacion, NoEncontrado
from tests.unit.dobles import NotificadorEspia, RelojFijo, RepositorioEnMemoria

LUNES_9H = datetime(2030, 1, 7, 9, 0)
PROFESIONALES = {"cardiologia": ["Dra. A", "Dr. B"], "dermatologia": ["Dr. C"]}


def solicitud(**cambios) -> dict:
    base = {
        "paciente": "Paciente Prueba",
        "telefono": "+34600111222",
        "especialidad": "dermatologia",
        "inicio": datetime(2030, 1, 8, 10, 0).isoformat(),
    }
    base.update(cambios)
    return base


@pytest.fixture
def repo():
    return RepositorioEnMemoria(PROFESIONALES)


@pytest.fixture
def aviso():
    return NotificadorEspia()


@pytest.fixture
def servicio(repo, aviso):
    return ServicioCitas(repo, aviso, RelojFijo(LUNES_9H))


def test_reservar_asigna_primer_profesional_y_avisa(servicio, aviso):
    r = servicio.reservar(solicitud())

    assert r == {
        "id": 1,
        "profesional": "Dr. C",
        "especialidad": "dermatologia",
        "inicio": "2030-01-08T10:00:00",
        "fin": "2030-01-08T10:30:00",
    }
    assert aviso.enviados == [
        (
            "+34600111222",
            "Cita confirmada",
            "ReservaSalud: cita de dermatologia el 08/01/2030 a las 10:00 con Dr. C. Ref. 1",
        )
    ]


def test_reservar_misma_hora_pasa_al_siguiente_profesional(servicio):
    inicio = datetime(2030, 1, 8, 10, 0).isoformat()
    servicio.reservar(solicitud(especialidad="cardiologia", inicio=inicio))

    segunda = servicio.reservar(solicitud(especialidad="cardiologia", inicio=inicio))

    assert segunda["profesional"] == "Dr. B"


def test_reservar_sin_profesionales_libres_da_conflicto(servicio):
    servicio.reservar(solicitud())

    with pytest.raises(Conflicto, match="No hay profesionales libres"):
        servicio.reservar(solicitud())


def test_reservar_en_el_pasado_se_rechaza(servicio):
    with pytest.raises(ErrorValidacion, match="No se puede reservar en el pasado"):
        servicio.reservar(solicitud(inicio=datetime(2030, 1, 7, 8, 45).isoformat()))


def test_reservar_sabado_se_rechaza_antes_que_los_15_minutos(servicio):
    sabado_10_10 = datetime(2030, 1, 12, 10, 10).isoformat()

    with pytest.raises(ErrorValidacion, match="fin de semana"):
        servicio.reservar(solicitud(inicio=sabado_10_10))


@pytest.mark.parametrize(
    ("hora", "minuto", "esperado"),
    [(7, 45, "Fuera del horario"), (19, 45, "Fuera del horario"), (10, 10, "cada 15 minutos")],
)
def test_reservar_horario_y_rejilla(servicio, hora, minuto, esperado):
    inicio = datetime(2030, 1, 8, hora, minuto).isoformat()

    with pytest.raises(ErrorValidacion, match=esperado):
        servicio.reservar(solicitud(inicio=inicio))


@pytest.mark.parametrize("hora", [(8, 0), (19, 30)])
def test_reservar_acepta_los_limites_del_horario(servicio, hora):
    inicio = datetime(2030, 1, 8, *hora).isoformat()

    assert servicio.reservar(solicitud(inicio=inicio))["inicio"] == inicio


def test_reservar_citas_solapadas_van_al_mismo_profesional_como_hoy(servicio):
    """Caracteriza el comportamiento actual (Issue #13): solo cuenta el inicio exacto."""
    a = servicio.reservar(solicitud(especialidad="cardiologia",
                                    inicio=datetime(2030, 1, 8, 10, 0).isoformat()))
    b = servicio.reservar(solicitud(especialidad="cardiologia",
                                    inicio=datetime(2030, 1, 8, 10, 15).isoformat()))

    assert a["profesional"] == b["profesional"] == "Dra. A"


def test_cancelar_justo_a_24_horas_se_permite(repo, aviso):
    inicio = LUNES_9H + timedelta(hours=24)
    repo.insertar(1, 1, "+34600111222", "dermatologia", inicio, inicio + timedelta(minutes=30))

    ServicioCitas(repo, aviso, RelojFijo(LUNES_9H)).cancelar(1)

    assert repo.obtener(1).estado == "cancelada"
    assert aviso.enviados[0][1] == "Cita cancelada"


def test_cancelar_un_segundo_antes_de_las_24_horas_se_rechaza(repo, aviso):
    inicio = LUNES_9H + timedelta(hours=24) - timedelta(seconds=1)
    repo.insertar(1, 1, "+34600111222", "dermatologia", inicio, inicio + timedelta(minutes=30))

    with pytest.raises(Conflicto, match="24 horas"):
        ServicioCitas(repo, aviso, RelojFijo(LUNES_9H)).cancelar(1)


def test_cancelar_cita_pasada_y_cita_inexistente(repo, aviso):
    pasada = LUNES_9H - timedelta(days=2)
    repo.insertar(1, 1, "+34600111222", "dermatologia", pasada, pasada + timedelta(minutes=30))
    servicio = ServicioCitas(repo, aviso, RelojFijo(LUNES_9H))

    with pytest.raises(Conflicto, match="ya ha pasado"):
        servicio.cancelar(1)
    with pytest.raises(NoEncontrado, match="no existe"):
        servicio.cancelar(99)


def test_cancelar_cita_ya_cancelada_se_comprueba_antes_que_el_pasado(repo, aviso):
    pasada = LUNES_9H - timedelta(days=2)
    repo.insertar(1, 1, "+34600111222", "dermatologia", pasada, pasada, estado="cancelada")

    with pytest.raises(Conflicto, match="ya estaba cancelada"):
        ServicioCitas(repo, aviso, RelojFijo(LUNES_9H)).cancelar(1)


def test_historial_devuelve_las_citas_del_telefono_ordenadas(servicio):
    servicio.reservar(solicitud(inicio=datetime(2030, 1, 9, 10, 0).isoformat()))
    servicio.reservar(solicitud(inicio=datetime(2030, 1, 8, 10, 0).isoformat()))

    historial = servicio.historial("+34 600 111 222")

    assert [h["inicio"] for h in historial] == ["2030-01-08T10:00:00", "2030-01-09T10:00:00"]
    assert historial[0]["estado"] == "activa"
