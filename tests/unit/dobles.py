"""Dobles de prueba para los puertos: sin PostgreSQL, SMTP ni reloj real."""

from datetime import datetime

from citas_api.dominio.agenda import Franja
from citas_api.dominio.modelos import Cita, CitaHistorial, Profesional, SolicitudValida


class RelojFijo:
    def __init__(self, ahora: datetime):
        self._ahora = ahora

    def ahora(self) -> datetime:
        return self._ahora


class NotificadorEspia:
    def __init__(self):
        self.enviados: list[tuple[str, str, str]] = []

    def avisar(self, telefono: str, asunto: str, texto: str) -> None:
        self.enviados.append((telefono, asunto, texto))


class RepositorioEnMemoria:
    def __init__(self, profesionales: dict[str, list[str]]):
        self._profesionales: list[tuple[int, str, str]] = []
        for esp, nombres in profesionales.items():
            for nombre in nombres:
                self._profesionales.append((len(self._profesionales) + 1, nombre, esp))
        self._citas: dict[int, dict] = {}

    def profesionales_de(self, especialidad: str) -> list[Profesional]:
        return [Profesional(i, n) for i, n, e in self._profesionales if e == especialidad]

    def franjas_activas(self, profesional_id: int) -> list[Franja]:
        return [
            Franja(c["profesional_id"], c["inicio"], c["fin"])
            for c in self._citas.values()
            if c["profesional_id"] == profesional_id and c["estado"] == "activa"
        ]

    def guardar(self, profesional_id: int, solicitud: SolicitudValida) -> int:
        nuevo = len(self._citas) + 1
        self._citas[nuevo] = {
            "profesional_id": profesional_id,
            "paciente": solicitud.paciente,
            "telefono": solicitud.telefono,
            "especialidad": solicitud.especialidad,
            "inicio": solicitud.inicio,
            "fin": solicitud.fin,
            "estado": "activa",
        }
        return nuevo

    def insertar(
        self,
        cita_id: int,
        profesional_id: int,
        telefono: str,
        especialidad: str,
        inicio: datetime,
        fin: datetime,
        estado: str = "activa",
    ) -> None:
        """Inserta una cita directamente, como hacen las pruebas de caracterización."""
        self._citas[cita_id] = {
            "profesional_id": profesional_id,
            "paciente": "Paciente",
            "telefono": telefono,
            "especialidad": especialidad,
            "inicio": inicio,
            "fin": fin,
            "estado": estado,
        }

    def obtener(self, cita_id: int) -> Cita | None:
        c = self._citas.get(cita_id)
        if c is None:
            return None
        return Cita(cita_id, c["telefono"], c["especialidad"], c["inicio"], c["estado"])

    def marcar_cancelada(self, cita_id: int) -> None:
        self._citas[cita_id]["estado"] = "cancelada"

    def historial(self, telefono: str) -> list[CitaHistorial]:
        nombres = {i: n for i, n, _ in self._profesionales}
        filas = [(i, c) for i, c in self._citas.items() if c["telefono"] == telefono]
        filas.sort(key=lambda par: (par[1]["inicio"], par[0]))
        return [
            CitaHistorial(
                i,
                nombres[c["profesional_id"]],
                c["especialidad"],
                c["inicio"],
                c["fin"],
                c["estado"],
            )
            for i, c in filas
        ]
