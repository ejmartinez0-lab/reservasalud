"""La API no debe arrancar con una credencial de base de datos por defecto."""

import os
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]


def test_main_exige_database_url_y_no_trae_credencial_por_defecto():
    entorno = {k: v for k, v in os.environ.items() if k != "DATABASE_URL"}
    entorno["PYTHONPATH"] = str(RAIZ / "src")
    r = subprocess.run(
        [sys.executable, "-c", "import citas_api.main"],
        env=entorno,
        cwd=RAIZ,
        capture_output=True,
        text=True,
        timeout=30,
    )
    assert r.returncode != 0
    assert "KeyError: 'DATABASE_URL'" in r.stderr
