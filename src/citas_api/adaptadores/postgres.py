from sqlalchemy import Engine, text

from citas_api.dominio.agenda import Franja
from citas_api.dominio.modelos import Cita, CitaHistorial, Profesional, SolicitudValida

PROFESIONALES = [
    ("Dra. Lucía Ferrer", "cardiologia"),
    ("Dr. Andrés Molina", "cardiologia"),
    ("Dra. Carmen Ibáñez", "cardiologia"),
    ("Dr. Pablo Santos", "dermatologia"),
    ("Dra. Elena Vidal", "dermatologia"),
    ("Dr. Javier Ortega", "medicina_general"),
    ("Dra. Nuria Campos", "medicina_general"),
    ("Dr. Sergio Prieto", "medicina_general"),
]


class RepositorioPostgres:
    def __init__(self, engine: Engine):
        self._engine = engine
        self.crear_tablas()

    def crear_tablas(self) -> None:
        with self._engine.begin() as conn:
            conn.execute(
                text(
                    "CREATE TABLE IF NOT EXISTS profesionales ("
                    " id SERIAL PRIMARY KEY, nombre TEXT NOT NULL,"
                    " especialidad TEXT NOT NULL)"
                )
            )
            conn.execute(
                text(
                    "CREATE TABLE IF NOT EXISTS citas ("
                    " id SERIAL PRIMARY KEY,"
                    " profesional_id INTEGER NOT NULL REFERENCES profesionales(id),"
                    " paciente TEXT NOT NULL, telefono TEXT NOT NULL,"
                    " especialidad TEXT NOT NULL, inicio TIMESTAMP NOT NULL,"
                    " fin TIMESTAMP NOT NULL, estado TEXT NOT NULL DEFAULT 'activa')"
                )
            )
            n = conn.execute(text("SELECT count(*) FROM profesionales")).scalar()
            if n == 0:
                for nombre, esp in PROFESIONALES:
                    conn.execute(
                        text("INSERT INTO profesionales (nombre, especialidad) VALUES (:n, :e)"),
                        {"n": nombre, "e": esp},
                    )

    def profesionales_de(self, especialidad: str) -> list[Profesional]:
        with self._engine.connect() as conn:
            filas = conn.execute(
                text("SELECT id, nombre FROM profesionales WHERE especialidad = :e ORDER BY id"),
                {"e": especialidad},
            ).all()
        return [Profesional(f.id, f.nombre) for f in filas]

    def franjas_activas(self, profesional_id: int) -> list[Franja]:
        with self._engine.connect() as conn:
            filas = conn.execute(
                text(
                    "SELECT profesional_id, inicio, fin FROM citas"
                    " WHERE profesional_id = :p AND estado = 'activa'"
                ),
                {"p": profesional_id},
            ).all()
        return [Franja(f.profesional_id, f.inicio, f.fin) for f in filas]

    def guardar(self, profesional_id: int, solicitud: SolicitudValida) -> int:
        with self._engine.begin() as conn:
            return conn.execute(
                text(
                    "INSERT INTO citas (profesional_id, paciente, telefono, especialidad,"
                    " inicio, fin) VALUES (:p, :pa, :t, :e, :i, :f) RETURNING id"
                ),
                {
                    "p": profesional_id,
                    "pa": solicitud.paciente,
                    "t": solicitud.telefono,
                    "e": solicitud.especialidad,
                    "i": solicitud.inicio,
                    "f": solicitud.fin,
                },
            ).scalar()

    def obtener(self, cita_id: int) -> Cita | None:
        with self._engine.connect() as conn:
            f = conn.execute(
                text("SELECT id, telefono, especialidad, inicio, estado FROM citas WHERE id = :id"),
                {"id": cita_id},
            ).first()
        if f is None:
            return None
        return Cita(f.id, f.telefono, f.especialidad, f.inicio, f.estado)

    def marcar_cancelada(self, cita_id: int) -> None:
        with self._engine.begin() as conn:
            conn.execute(
                text("UPDATE citas SET estado = 'cancelada' WHERE id = :id"), {"id": cita_id}
            )

    def historial(self, telefono: str) -> list[CitaHistorial]:
        with self._engine.connect() as conn:
            filas = conn.execute(
                text(
                    "SELECT c.id, p.nombre, c.especialidad, c.inicio, c.fin, c.estado"
                    " FROM citas c JOIN profesionales p ON p.id = c.profesional_id"
                    " WHERE c.telefono = :tel ORDER BY c.inicio, c.id"
                ),
                {"tel": telefono},
            ).all()
        return [
            CitaHistorial(f.id, f.nombre, f.especialidad, f.inicio, f.fin, f.estado)
            for f in filas
        ]
