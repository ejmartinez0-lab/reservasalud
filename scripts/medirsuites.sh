#!/usr/bin/env bash
# Mide cinco ejecuciones de cada suite (caracterización y unitarias) y calcula la media.
set -u
rm -f /tmp/car*.xml /tmp/uni*.xml
for i in 1 2 3 4 5; do pytest -q -p no:cacheprovider -m caracterizacion --junitxml=/tmp/car$i.xml | tail -1; done
for i in 1 2 3 4 5; do pytest -q -p no:cacheprovider -m "not caracterizacion" --junitxml=/tmp/uni$i.xml | tail -1; done
python3 - <<'PY'
import xml.etree.ElementTree as ET
for s in ("car", "uni"):
    tiempos = [
        sum(float(c.get("time")) for c in ET.parse(f"/tmp/{s}{i}.xml").getroot().iter("testcase"))
        for i in range(1, 6)
    ]
    n = sum(1 for _ in ET.parse(f"/tmp/{s}1.xml").getroot().iter("testcase"))
    media = sum(tiempos) / 5
    print(s, n, "pruebas", "media", round(media, 3), "s", round(media / n * 1000, 1), "ms/prueba")
PY
