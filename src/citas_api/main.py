"""Punto de entrada: compone adaptadores, servicio y API (raíz de composición)."""

import os

from sqlalchemy import create_engine

from citas_api.adaptadores.postgres import RepositorioPostgres
from citas_api.adaptadores.reloj import RelojSistema
from citas_api.adaptadores.smtp import NotificadorSMTP
from citas_api.api.app import crear_app
from citas_api.aplicacion.servicio import ServicioCitas

URL_BD = os.environ.get(
    "DATABASE_URL",
    "postgresql+psycopg://reservasalud:reservasalud@localhost:15432/reservasalud",
)

servicio = ServicioCitas(
    RepositorioPostgres(create_engine(URL_BD)),
    NotificadorSMTP(
        os.environ.get("SMTP_HOST", "localhost"), int(os.environ.get("SMTP_PORT", "11025"))
    ),
    RelojSistema(),
)
app = crear_app(servicio)
