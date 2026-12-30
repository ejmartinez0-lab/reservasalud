"""Punto de entrada: compone adaptadores, servicio y API (raíz de composición)."""

import os

from sqlalchemy import create_engine

from citas_api.adaptadores.postgres import RepositorioPostgres
from citas_api.adaptadores.reloj import RelojSistema
from citas_api.adaptadores.smtp import NotificadorSMTP
from citas_api.api.app import crear_app
from citas_api.aplicacion.servicio import ServicioCitas

# Sin valor por defecto: la credencial no vive en el código (Sonar S6698).
URL_BD = os.environ["DATABASE_URL"]

servicio = ServicioCitas(
    RepositorioPostgres(create_engine(URL_BD)),
    NotificadorSMTP(
        os.environ.get("SMTP_HOST", "localhost"), int(os.environ.get("SMTP_PORT", "11025"))
    ),
    RelojSistema(),
)
app = crear_app(servicio)
