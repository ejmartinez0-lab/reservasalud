# Índice de evidencias · Lab 2 · E007

| ID | Qué demuestra | Archivo | Commit | Enlace (PR, ejecución del pipeline o Release) |
|---|---|---|---|---|
| E1 | Versiones del equipo | [E1_20261229T110851Z.txt](E1_20261229T110851Z.txt) | `ee968bf` | [PR #6](https://github.com/ejmartinez0-lab/reservasalud/pull/6) |
| E2 | Push directo a main rechazado por el ruleset | [E2_20261229T110852Z.txt](E2_20261229T110852Z.txt) | `76d8414` | [PR #6](https://github.com/ejmartinez0-lab/reservasalud/pull/6) |
| E2b | Ruleset activo en el repositorio | [E2b_20261229T110855Z.txt](E2b_20261229T110855Z.txt) | `ee968bf` | [PR #6](https://github.com/ejmartinez0-lab/reservasalud/pull/6) |
| E3 | Reserva creada, historial y SMS en Mailpit | [E3_20261229T113512Z.txt](E3_20261229T113512Z.txt) | `2e73d0b` | [PR #7](https://github.com/ejmartinez0-lab/reservasalud/pull/7) |
| E4 | Línea base de SonarQube Cloud en main | [E4_20261229T135435Z.txt](E4_20261229T135435Z.txt) | `c9e93df` | [PR #9](https://github.com/ejmartinez0-lab/reservasalud/pull/9) |
| E5 | Hotspots y bus factor del historial y VG con Ruff | [E5_20261229T172921Z.txt](E5_20261229T172921Z.txt) | `f5126e5` | [PR #9](https://github.com/ejmartinez0-lab/reservasalud/pull/9) |
| E7a | Prueba de inyección SQL en rojo antes de corregir | [E7a_20261229T210132Z.txt](E7a_20261229T210132Z.txt) | `074ed9b` | [PR #15](https://github.com/ejmartinez0-lab/reservasalud/pull/15) |
| E7b | Prueba de inyección SQL en verde tras corregir | [E7b_20261229T213408Z.txt](E7b_20261229T213408Z.txt) | `95491cb` | [PR #15](https://github.com/ejmartinez0-lab/reservasalud/pull/15) |
| E6 | Suite de caracterización completa en verde | [E6_20261229T213409Z.txt](E6_20261229T213409Z.txt) | `95491cb` | [PR #15](https://github.com/ejmartinez0-lab/reservasalud/pull/15) |
| E8 | Revisión de la IA guardada sin retocar, con herramienta, fecha y modo en la primera línea | [E8_20261229T232816Z.txt](E8_20261229T232816Z.txt) | `6882a1f` | [PR #20](https://github.com/ejmartinez0-lab/reservasalud/pull/20) |
| E9 | Refactorización por pasos y caracterización en verde sin el servicio heredado | [E9_20261230T095345Z.txt](E9_20261230T095345Z.txt) | `4524f50` | [PR #27](https://github.com/ejmartinez0-lab/reservasalud/pull/27) |
| E10a | Medición: cinco ejecuciones de cada suite | [E10a_20261230T095352Z.txt](E10a_20261230T095352Z.txt) | `4524f50` | [PR #27](https://github.com/ejmartinez0-lab/reservasalud/pull/27) |
| E10b | Pruebas unitarias en verde con Docker parado | [E10b_20261230T095636Z.txt](E10b_20261230T095636Z.txt) | `4524f50` | [PR #27](https://github.com/ejmartinez0-lab/reservasalud/pull/27) |
| E11a | Prueba de fuego: dos contratos rotos | [E11a_20261230T121148Z.txt](E11a_20261230T121148Z.txt) | `6434028` | [PR #32](https://github.com/ejmartinez0-lab/reservasalud/pull/32) |
| E11b | Tres contratos de arquitectura cumplidos | [E11b_20261230T121149Z.txt](E11b_20261230T121149Z.txt) | `6434028` | [PR #32](https://github.com/ejmartinez0-lab/reservasalud/pull/32) |
| E11b | Tres contratos de arquitectura cumplidos (pydantic prohibido en casos de uso) | [E11b_20261230T123225Z.txt](E11b_20261230T123225Z.txt) | `9e7222e` | [PR #32](https://github.com/ejmartinez0-lab/reservasalud/pull/32) |
| E13a | G1 bloquea la CVE: Trivy en rojo | [E13a_20261230T125030Z.txt](E13a_20261230T125030Z.txt) | `bf00c24` | [ejecución](https://github.com/ejmartinez0-lab/reservasalud/actions/runs/52753252281) |
| E13b | G1 y G2 en verde: cuatro checks superados | [E13b_20261230T130334Z.txt](E13b_20261230T130334Z.txt) | `09aa5a2` | [ejecución](https://github.com/ejmartinez0-lab/reservasalud/actions/runs/52755415040) |
| E12a | G0 Gitleaks bloquea un secreto (token falso) | [E12a_20261230T145104Z.txt](E12a_20261230T145104Z.txt) | `6af8a63` | [PR #39](https://github.com/ejmartinez0-lab/reservasalud/pull/39) |
| E12b | G0 import-linter bloquea un import prohibido | [E12b_20261230T145105Z.txt](E12b_20261230T145105Z.txt) | `6af8a63` | [PR #39](https://github.com/ejmartinez0-lab/reservasalud/pull/39) |
| E12b | G0 import-linter bloquea un import prohibido (dominio importa sqlalchemy) | [E12b_20261230T145203Z.txt](E12b_20261230T145203Z.txt) | `6af8a63` | [PR #39](https://github.com/ejmartinez0-lab/reservasalud/pull/39) |
| E14a | G1 SAST (Semgrep) bloquea con la regla propia sql-construida-con-cadenas | [E14a_20261230T145614Z.txt](E14a_20261230T145614Z.txt) | `c256500` | [ejecución](https://github.com/ejmartinez0-lab/reservasalud/actions/runs/52774713813) |
| E14b | G3 la fusión sin aprobación se rechaza | [E14b_20261230T145619Z.txt](E14b_20261230T145619Z.txt) | `c256500` | [PR #37](https://github.com/ejmartinez0-lab/reservasalud/pull/37) |
| E14c | G3 estado del PR sin aprobación (REVIEW_REQUIRED) | [E14c_20261230T145620Z.txt](E14c_20261230T145620Z.txt) | `c256500` | [PR #37](https://github.com/ejmartinez0-lab/reservasalud/pull/37) |
| E15 | Release v1.0.0 publicada desde main | [E15_20261230T152459Z.txt](E15_20261230T152459Z.txt) | `e19a139` | [Release v1.0.0](https://github.com/ejmartinez0-lab/reservasalud/releases/tag/v1.0.0) |
| E15 | Release v1.0.0 con notas y paquete de evidencias | [E15_20261230T153643Z.txt](E15_20261230T153643Z.txt) | `29420f4` | [Release v1.0.0](https://github.com/ejmartinez0-lab/reservasalud/releases/tag/v1.0.0) |
| E13c | Detalle del log de Trivy de la ejecución de E13a: 4 HIGH en python-multipart 0.0.17 | [E13c_20261230T155108Z.txt](E13c_20261230T155108Z.txt) | `52c2a4f` | [ejecución](https://github.com/ejmartinez0-lab/reservasalud/actions/runs/52753252281) |
| E13d | Alertas de Dependabot de python-multipart: 8, todas corregidas | [E13d_20261230T155110Z.txt](E13d_20261230T155110Z.txt) | `52c2a4f` | [alertas](https://github.com/ejmartinez0-lab/reservasalud/security/dependabot) |
| E15 | Release v1.0.0 con el paquete de evidencias final (incluye E13c, E13d y el PR #49) | [E15_20261230T161553Z.txt](E15_20261230T161553Z.txt) | `654052c` | [Release v1.0.0](https://github.com/ejmartinez0-lab/reservasalud/releases/tag/v1.0.0) |
