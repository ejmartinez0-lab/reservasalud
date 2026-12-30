from fastapi import FastAPI, Request, Response
from fastapi.responses import JSONResponse
from pydantic import BaseModel

from citas_api.aplicacion.servicio import ServicioCitas
from citas_api.dominio.errores import Conflicto, ErrorDominio, ErrorValidacion, NoEncontrado
from citas_api.dominio.reglas import DURACIONES

CODIGOS = {ErrorValidacion: 422, Conflicto: 409, NoEncontrado: 404}


class SolicitudCita(BaseModel):
    paciente: str
    telefono: str
    especialidad: str
    inicio: str


def crear_app(servicio: ServicioCitas) -> FastAPI:
    app = FastAPI(title="ReservaSalud · citas-api", version="0.9.0")

    @app.exception_handler(ErrorDominio)
    def _error_dominio(_: Request, error: ErrorDominio) -> JSONResponse:
        return JSONResponse(status_code=CODIGOS[type(error)], content={"detail": error.detalle})

    @app.get("/salud")
    def salud():
        return {"estado": "ok"}

    @app.get("/especialidades")
    def especialidades():
        return [{"especialidad": e, "duracion_min": d} for e, d in DURACIONES.items()]

    @app.post("/citas", status_code=201)
    def reservar(solicitud: SolicitudCita):
        return servicio.reservar(solicitud.model_dump())

    @app.delete("/citas/{cita_id}", status_code=204)
    def cancelar(cita_id: int):
        servicio.cancelar(cita_id)
        return Response(status_code=204)

    @app.get("/pacientes/{telefono}/citas")
    def historial(telefono: str):
        return servicio.historial(telefono)

    return app
