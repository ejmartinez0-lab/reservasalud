"""Puertos: lo que la aplicación necesita del mundo exterior."""

from datetime import datetime
from typing import Protocol

from citas_api.dominio.agenda import Franja
from citas_api.dominio.modelos import Cita, CitaHistorial, Profesional, SolicitudValida


class Reloj(Protocol):
    def ahora(self) -> datetime: ...


class Notificador(Protocol):
    def avisar(self, telefono: str, asunto: str, texto: str) -> None: ...


class RepositorioCitas(Protocol):
    def profesionales_de(self, especialidad: str) -> list[Profesional]: ...

    def franjas_activas(self, profesional_id: int) -> list[Franja]: ...

    def guardar(self, profesional_id: int, solicitud: SolicitudValida) -> int: ...

    def obtener(self, cita_id: int) -> Cita | None: ...

    def marcar_cancelada(self, cita_id: int) -> None: ...

    def historial(self, telefono: str) -> list[CitaHistorial]: ...
