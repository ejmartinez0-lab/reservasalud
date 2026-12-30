# ADR-0002: Convertir la arquitectura en una prueba automática con import-linter

- **Estado:** aceptada
- **Fecha:** 2026-12-30
- **Decisores:** responsable de calidad de citas-api

## Contexto
La ADR-0001 prometía que el dominio quedaría aislado de frameworks e infraestructura, sin dependencias hacia fuera. Hoy hay datos que lo respaldan: el grafo tiene 25 archivos y 34 dependencias, y los tres contratos se cumplen en estado normal ("Contracts: 3 kept, 0 broken", evidencia E11b). El contrato de capas fija la dirección api > adaptadores > aplicacion > dominio, y los dos contratos forbidden impiden que dominio y casos de uso importen frameworks o infraestructura. La promesa de la ADR-0001 ya no es solo una intención escrita: se puede comprobar con una ejecución.

Prueba de fuego (evidencia E11a): añadí dos líneas a dominio/modelos.py (import smtplib y from sqlalchemy import text) y el fallo salió al momento: "Contracts: 1 kept, 2 broken", código de salida 1. En un PR de 300 líneas con solo revisión manual, esas dos líneas se pierden entre el ruido del diff, y más si el revisor no está pensando en qué capa importa qué. La prueba no se cansa y no depende de que alguien mire en el sitio correcto.

## Opciones consideradas
1. **Revisión manual.** Ventaja: aporta criterio que la herramienta no tiene, como la intención del cambio o si un import tiene sentido de diseño aunque esté permitido. Límite: no es exhaustiva, no escala a PRs grandes y no detecta cadenas transitivas de forma fiable. En mi prueba de fuego, el contrato de casos de uso se rompió sin que yo tocara aplicacion; eso una lectura manual no lo ve.
2. **Prueba propia con el módulo ast.** Tendría que programar bastante: recorrer todos los módulos, extraer los imports con ast, resolver nombres relativos y absolutos a módulos reales, construir el grafo de dependencias y calcular el cierre transitivo, no solo los imports directos. Después, comprobar cada camino contra la lista de módulos prohibidos. La cadena aplicacion.puertos -> dominio.modelos -> smtplib solo se ve si hago ese cierre transitivo. import-linter ya lo da hecho.
3. **import-linter con contratos en pyproject.toml** (elegida).

## Decisión
Adopto import-linter con los tres contratos: capas, dominio forbidden (fastapi, starlette, pydantic, sqlalchemy, psycopg, smtplib, httpx) y casos de uso forbidden (fastapi, starlette, pydantic, sqlalchemy, psycopg, smtplib).

Hacen falta contratos forbidden porque el contrato de capas comprueba la dirección entre capas del proyecto, pero no qué paquetes externos importa cada una. Por eso siguió KEPT durante la prueba de fuego aunque el dominio tuviera smtplib y sqlalchemy dentro: son módulos externos, no capas. Un contrato de capas no ve eso; un contrato forbidden sí.

pydantic está prohibido en el dominio porque es un framework de validación y serialización ligado a esquemas de entrada, y el dominio no debe conocerlos. En el contrato de casos de uso, pydantic quedó al principio fuera de la lista sin una razón técnica fuerte: lo comprobé con grep -rn "pydantic" src/citas_api/aplicacion src/citas_api/dominio y no lo importa nadie. La validación de entrada vive en api/app.py con SolicitudCita, y los casos de uso usan las reglas puras del dominio, así que pydantic no hace falta en aplicacion. Lo añado también a la lista forbidden de casos de uso: el coste es mínimo y el contrato queda más estricto. Si en el futuro aplicacion necesita pydantic, se discute con una ADR de excepción.

## Consecuencias
- Positivas: en la Parte I, los contratos entrarán en el pre-commit (G0) y en el pipeline (G1). Dejan de depender de que alguien se acuerde de ejecutarlos a mano; una violación bloquea el commit o el merge en lugar de esperar a que alguien la vea.
- Negativas (lo que aceptamos pagar): alguien puede añadir ignore_imports y silenciar un contrato. La regla de equipo que lo controla: cualquier ignore_imports exige una ADR que documente la excepción y la justifique, y el revisor del PR comprueba que no se ha añadido un ignore_imports sin esa ADR. Si aparece en un diff sin ADR, se bloquea la revisión.
- Cómo sabremos si nos equivocamos (indicador y umbral): un ignore_imports en un diff sin ADR que lo justifique, o un contrato roto que llegue a main (umbral: cero en ambos casos).
