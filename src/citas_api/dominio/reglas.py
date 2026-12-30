"""Reglas de negocio de las citas. Funciones puras: reciben la hora, no la leen."""

from datetime import datetime, time, timedelta

from citas_api.dominio.errores import Conflicto, ErrorValidacion, NoEncontrado
from citas_api.dominio.modelos import Cita, SolicitudValida

DURACIONES = {"cardiologia": 45, "dermatologia": 30, "medicina_general": 30}

APERTURA = time(8, 0)
ULTIMO_INICIO = time(19, 30)
ANTELACION_CANCELACION = timedelta(hours=24)


def _normalizar_telefono(datos: dict) -> str:
    if not datos.get("paciente") or not datos.get("telefono"):
        raise ErrorValidacion("Faltan datos del paciente")
    tel = datos["telefono"].replace(" ", "")
    digitos = tel.lstrip("+")
    if not digitos.isdigit() or len(digitos) < 9:
        raise ErrorValidacion("Teléfono no válido")
    return tel


def _parsear_inicio(datos: dict) -> datetime:
    try:
        return datetime.fromisoformat(datos.get("inicio", ""))
    except ValueError:
        raise ErrorValidacion("Fecha no válida") from None


def _validar_calendario(inicio: datetime, ahora: datetime) -> None:
    if inicio < ahora:
        raise ErrorValidacion("No se puede reservar en el pasado")
    if inicio.weekday() >= 5:
        raise ErrorValidacion("La consulta no abre en fin de semana")


def _validar_horario(inicio: datetime) -> None:
    if inicio.minute % 15 != 0 or inicio.second != 0:
        raise ErrorValidacion("Las citas empiezan cada 15 minutos")
    if inicio.time() < APERTURA or inicio.time() > ULTIMO_INICIO:
        raise ErrorValidacion("Fuera del horario de consulta")


def validar_solicitud(datos: dict, ahora: datetime) -> SolicitudValida:
    """Aplica las reglas de reservar en el mismo orden que el código heredado."""
    esp = datos.get("especialidad")
    if esp not in DURACIONES:
        raise ErrorValidacion("Especialidad desconocida")
    tel = _normalizar_telefono(datos)
    inicio = _parsear_inicio(datos)
    _validar_calendario(inicio, ahora)
    _validar_horario(inicio)
    fin = inicio + timedelta(minutes=DURACIONES[esp])
    return SolicitudValida(datos["paciente"], tel, esp, inicio, fin)


def validar_cancelacion(cita: Cita | None, ahora: datetime) -> Cita:
    """Aplica las reglas de cancelar en el mismo orden que el código heredado."""
    if cita is None:
        raise NoEncontrado("La cita no existe")
    if cita.estado != "activa":
        raise Conflicto("La cita ya estaba cancelada")
    if cita.inicio < ahora:
        raise Conflicto("La cita ya ha pasado")
    if cita.inicio - ahora < ANTELACION_CANCELACION:
        raise Conflicto("Solo se puede cancelar con 24 horas de antelación")
    return cita
