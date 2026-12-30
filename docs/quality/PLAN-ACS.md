# Plan de ACS · ReservaSalud · v0.1

| Versión | Fecha | Autor | Cambios |
|---|---|---|---|
| 0.0 | — | — | Plantilla vacía |
| 0.1 | 2026-12-29 | E007 | Primera versión para citas-api: requisitos RC-1 a RC-6, gates G0 a G3, roles, riesgos y línea base |

## 1. Propósito, alcance y contexto  ·  Lab 2

citas-api es el servicio FastAPI de ReservaSalud para reservar, cancelar y consultar el historial de citas. Lo usan pacientes desde web o curl y personal de clínica.

Línea base de la Parte C: 431 LOC, maintainability A (sqale 1.0), deuda 36 min, ratio 0,3 % (banda A), duplicación 0 %, VG máxima 13 en `reservar`, 7 vulnerabilidades (3 Blocker: inyección SQL en `historial()` y contraseña de PostgreSQL en claro), casi ninguna prueba automática (1 función) y la regla de 24 h de `cancelar` depende del reloj.

Se incluye la tabla RC-1 a RC-6, con RC-1 y RC-2 de la guía y RC-3 a RC-6 propias.

| ID | Característica (subcaracterística) | Requisito medible | Cómo se mide (evidencia) |
|---|---|---|---|
| RC-1 | Seguridad (confidencialidad) | 0 vulnerabilidades altas o críticas abiertas más allá del plazo del §8 | Semgrep y Trivy en G1, SonarQube Cloud en G2 |
| RC-2 | Mantenibilidad (modularidad) | 0 contratos de arquitectura rotos en main | import-linter en G0 y G1 |
| RC-3 | Testability (capacidad para ser probado) | Cobertura de ramas de `src/citas_api` ≥ 60 % en G1 y ≥ 80 % del código nuevo en G2 | pytest-cov en GitHub Actions; informe en el run de G1 |
| RC-4 | Mantenibilidad (analizabilidad) | VG ≤ 10 en los paquetes nuevos (`dominio/`, `aplicacion/`, `adaptadores/`), con aviso desde 8; el código heredado se mide pero no bloquea hasta la Parte G.6 | `ruff check --select C901` sobre los paquetes nuevos en G0 y G1 |
| RC-5 | Testability (determinismo) | 0 pruebas que dependan de `datetime.now()` sin reloj inyectado o congelado | Revisión en PR y pytest con reloj inyectado o freezegun; búsqueda de `datetime.now` en tests |
| RC-6 | Fiabilidad (SLO borrador, aún no medible) | p95 de latencia de «Reservar cita» < 500 ms y disponibilidad ≥ 99 % mensual (objetivos provisionales, sin datos de producción; se validan en el Lab 5) | Lab 5: métricas de la API y panel de SLO |

Los umbrales salen de la línea base: la cobertura actual es casi nula (1 función), la VG máxima es 13 en `reservar` y la duplicación es 0 %. RC-6 no se puede medir todavía porque no hay métricas de producción; se medirá en el Lab 5.

## 2. Marco normativo  ·  Lab 2

- **RGPD:** los datos de salud son categoría especial, así que las pruebas usan datos sintéticos, sin datos reales en tests, logs ni prompts, y hay que valorar el impacto en protección de datos y la notificación de brechas en 72 h.
- **NIS2 (posición provisional):** provisionalmente dentro de alcance: ReservaSalud presta un servicio SaaS a clínicas privadas del sector salud, que NIS2 puede tratar como entidades esenciales o importantes según su tamaño, y que deben gestionar la seguridad de sus proveedores de software (art. 21). Se confirma con la Práctica 2.
- **CRA:** no lo aplico ahora porque el servicio no se distribuye como producto con elementos digitales, pero lo vigilo.
- **AI Act:** la IA de sugerencia de huecos se clasifica como riesgo mínimo según el plan y se comprueba en el Lab 3.

## 3. Organización y roles  ·  Lab 2

| Actividad | Autor (E007) | Revisor asignado | Tech Lead (profesor) |
|---|---|---|---|
| Escribir código y pruebas | R, A | C | I |
| Revisar el PR y aprobar su fusión (G3, code owner) | C | R, A | I |
| Aprobar cada versión del plan | C | C | R, A |
| Gestionar vulnerabilidad | R, A | C | I |
| Declarar uso de IA | R, A | C | I |

El autor es R y A en lo que produce y declara; el revisor es R y A en la revisión del PR; el Tech Lead es R y A en la aprobación de cada versión del plan. La fusión de cada PR la aprueba el code owner (revisor asignado), como exige G3.

## 4. Objetivos de calidad (SLI, SLO y presupuesto de error)  ·  Lab 5

Pendiente. Se completa en el Lab 5; el borrador está en RC-6.

## 5. Estándares y Definition of Done  ·  Lab 2

Un PR está terminado cuando: mensajes en Conventional Commits, Issue enlazado, gates G0 a G3 en verde, pruebas de caracterización en verde, uso de IA declarado en `docs/lab2-ia.md` y una aprobación de un propietario del código.

## 6. Estrategia de pruebas  ·  Lab 2 (inicio) y Lab 3

Pirámide: muchas unitarias con pytest sobre `ServicioCitas` usando dobles de repositorio, reloj y SMTP; algunas de integración con TestClient y SQLite en memoria o PostgreSQL real en Docker; pocas de extremo a extremo con Docker Compose, PostgreSQL real y SMTP falso.

## 7. Quality Gates  ·  Lab 2 (G0–G3), Lab 3 (G5), Lab 4 (G4), Lab 5 (G6)

| Gate | Criterio | Umbral | Acción | Responsable | Evidencia |
|---|---|---|---|---|---|
| G0 | Antes de cada commit: estilo, secretos, arquitectura | Ruff sin errores (C901 ≤ 10 solo en los paquetes nuevos, RC-4), Gitleaks sin secretos, import-linter 0 contratos rotos | Hard | Autor | Log de pre-commit y `.pre-commit-config.yaml`; implantado (E12a, E12b) |
| G1 | En cada PR: build, pruebas, SAST, SCA | Build OK, pytest verde, cobertura de ramas de `src/citas_api` ≥ 60 % (RC-3), Semgrep 0 high/critical, Trivy 0 high/critical | Hard | Autor y revisor | Run de GitHub Actions (`calidad.yml`); implantado (E13a, E13b, E14a) |
| G2 | Calidad del código nuevo | 0 issues nuevos Blocker/Critical, ratio de deuda nuevo ≤ 5 %, duplicación ≤ 3 %, cobertura ≥ 80 % y hotspots revisados | Hard en Blocker/Critical y en cobertura ≥ 80 %; soft en el resto | Revisor | Decoración de PR en SonarQube Cloud; implantado (check `G2 · SonarQube Cloud (Sonar way)`, E13b) |
| G3 | Aprobación de propietario | 1 aprobación | Hard | Revisor asignado | Ruleset de GitHub y CODEOWNERS; implantado (E2, E14b, E14c) |
| G4 | Planificado, Lab 4. Criterio según Tema 3 §3.4.3 | Pendiente | Pendiente | Pendiente | Pendiente |
| G5 | Planificado, Lab 3. Criterio según Tema 3 §3.4.3 | Pendiente | Pendiente | Pendiente | Pendiente |
| G6 | Planificado, Lab 5. Criterio según Tema 3 §3.4.3 | Pendiente | Pendiente | Pendiente | Pendiente |

G0 a G3 están implantados y se ha visto cada uno bloquear: E2, E12a, E12b, E13a, E14a, E14b y E14c.

## 8. Seguridad y cadena de suministro  ·  Lab 2 y Lab 4

Plazos, contados desde la detección: crítica 48 h y alta 7 días. Controles al terminar: Semgrep, Trivy, SonarQube Cloud, Gitleaks, revisión de dependencias, borrador privado de Security Advisory para vulnerabilidades, contraseñas fuera del código y SQL parametrizado.

## 9. Despliegue y gestión de cambios  ·  Lab 4

Pendiente. Se completa en el Lab 4.

## 10. Observabilidad e incidentes  ·  Lab 5

Pendiente. Se completa en el Lab 5.

## 11. Fiabilidad y resiliencia  ·  Lab 5

Pendiente. Se completa en el Lab 5.

## 12. Métricas e informes  ·  Lab 2 (línea base) y Lab 5

| Medida | Línea base (Parte C) | v1.0.0 |
|---|---|---|
| Lines of Code | 431 | 350 |
| Ratio de deuda | 0,3 % | 0,0 % |
| Duplicación | 0 % | 0 % |
| VG máxima | 13 (`reservar`) | 7 (`crear_app`) |
| Vulnerabilidades | 7 (3 Blocker) | 0 |
| Pruebas automáticas | 1 función | 63 (36 de caracterización y 27 unitarias; cobertura 99.6 %) |
| Regla de 24 h determinista | No | Sí |

## 13. Riesgos  ·  Lab 2

| Riesgo | Probabilidad | Impacto | Mitigación | Responsable | Detectado | Plazo |
|---|---|---|---|---|---|---|
| Bus factor: 80 % de cambios de `servicio_citas.py` en una persona | Alta | Alta | Transferencia de conocimiento, pair review, ADR y refactor a puertos y adaptadores | Autor (E007) | 2026-12-29 | Parte G |
| Inyección SQL en `historial()` | Alta (ya existe) | Crítica | Prueba en rojo y corrección en la Parte E; advisory privado | Autor (E007) | 2026-12-29 | Parte E |
| Contraseña de PostgreSQL en claro en el código (Blocker de la línea base) | Alta (ya existe) | Crítica | Resuelto el 2026-12-30 (#41): `DATABASE_URL` es obligatoria y `main.py` ya no trae contraseña por defecto; lo comprueba `tests/unit/test_configuracion.py` y Sonar ya no marca S6698. La contraseña `reservasalud` que sigue en `compose.yaml`, en el workflow de CI y en el `conftest.py` es la de un contenedor local con datos sintéticos, no la de un entorno real, por lo que no se rota. | Autor (E007) | 2026-12-29 | Parte I (resuelto 2026-12-30) |
| Si el SMTP falla después de confirmar la cita, la cita queda guardada, no se envía el aviso y la API devuelve 500; no hay rollback | Media | Media | Guardar el aviso pendiente y enviarlo después, o capturar la excepción; prueba con SMTP falso | Autor (E007) | 2026-12-29 | Parte G |
| Pruebas dependientes del reloj | Media | Media | Inyectar reloj y congelar el tiempo en tests | Autor (E007) | 2026-12-29 | Parte G |
| Ausencia de pruebas automáticas | Alta | Alta | Pruebas de caracterización antes de refactorizar | Autor (E007) | 2026-12-29 | Parte E |

## 14. Mejora continua y revisión  ·  Lab 2

El plan se revisa cada dos semanas y al cierre de cada laboratorio. Cada versión la aprueba el Tech Lead (profesor); la fusión de cada PR, el code owner (G3). El historial queda en git, en docs/quality/PLAN-ACS.md y en la tabla de versiones.
