"""Casos de uso de citas. No importa FastAPI, SQLAlchemy ni smtplib."""

from citas_api.aplicacion.puertos import Notificador, Reloj, RepositorioCitas
from citas_api.dominio.agenda import Franja, solapa
from citas_api.dominio.errores import Conflicto
from citas_api.dominio.modelos import Profesional, SolicitudValida
from citas_api.dominio.reglas import validar_cancelacion, validar_solicitud


class ServicioCitas:
    def __init__(self, repositorio: RepositorioCitas, notificador: Notificador, reloj: Reloj):
        self._repo = repositorio
        self._notificador = notificador
        self._reloj = reloj

    def reservar(self, datos: dict) -> dict:
        solicitud = validar_solicitud(datos, self._reloj.ahora())
        profesional = self._primer_libre(solicitud)
        cita_id = self._repo.guardar(profesional.id, solicitud)
        self._notificador.avisar(
            solicitud.telefono,
            "Cita confirmada",
            "ReservaSalud: cita de "
            + solicitud.especialidad
            + " el "
            + solicitud.inicio.strftime("%d/%m/%Y")
            + " a las "
            + solicitud.inicio.strftime("%H:%M")
            + " con "
            + profesional.nombre
            + ". Ref. "
            + str(cita_id),
        )
        return {
            "id": cita_id,
            "profesional": profesional.nombre,
            "especialidad": solicitud.especialidad,
            "inicio": solicitud.inicio.isoformat(),
            "fin": solicitud.fin.isoformat(),
        }

    def cancelar(self, cita_id: int) -> None:
        cita = validar_cancelacion(self._repo.obtener(cita_id), self._reloj.ahora())
        self._repo.marcar_cancelada(cita_id)
        self._notificador.avisar(
            cita.telefono,
            "Cita cancelada",
            "ReservaSalud: se ha cancelado su cita de "
            + cita.especialidad
            + " del "
            + cita.inicio.strftime("%d/%m/%Y")
            + " a las "
            + cita.inicio.strftime("%H:%M")
            + ". Ref. "
            + str(cita_id),
        )

    def historial(self, telefono: str) -> list[dict]:
        citas = self._repo.historial(telefono.replace(" ", ""))
        return [
            {
                "id": c.id,
                "profesional": c.profesional,
                "especialidad": c.especialidad,
                "inicio": c.inicio.isoformat(),
                "fin": c.fin.isoformat(),
                "estado": c.estado,
            }
            for c in citas
        ]

    def _primer_libre(self, solicitud: SolicitudValida) -> Profesional:
        for profesional in self._repo.profesionales_de(solicitud.especialidad):
            candidata = Franja(profesional.id, solicitud.inicio, solicitud.fin)
            ocupadas = self._repo.franjas_activas(profesional.id)
            if not any(solapa(candidata, f) for f in ocupadas):
                return profesional
        raise Conflicto("No hay profesionales libres")
