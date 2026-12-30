"""Datos que circulan entre el dominio, la aplicación y los adaptadores."""

from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class Profesional:
    id: int
    nombre: str


@dataclass(frozen=True)
class SolicitudValida:
    """Solicitud que ya pasó todas las reglas de `reservar`."""

    paciente: str
    telefono: str
    especialidad: str
    inicio: datetime
    fin: datetime


@dataclass(frozen=True)
class Cita:
    id: int
    telefono: str
    especialidad: str
    inicio: datetime
    estado: str


@dataclass(frozen=True)
class CitaHistorial:
    id: int
    profesional: str
    especialidad: str
    inicio: datetime
    fin: datetime
    estado: str
