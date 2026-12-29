# ADR-0001: Refactorizar citas-api a puertos y adaptadores

- **Estado:** propuesta; pasa a aceptada cuando el revisor asignado aprueba y se fusiona el PR #11
- **Fecha:** 2026-12-29
- **Decisores:** Autor (E007), revisor asignado y Tech Lead (profesor)

## Contexto
La Parte C deja números que justifican revisar la arquitectura: `reservar` tiene VG 13, `servicio_citas.py` es el hotspot con 240 frente a 15 de `main.py`, el 80 % de los cambios del archivo los hizo una sola persona y hay tres dependencias externas sin sustituir: PostgreSQL, SMTP y el reloj. Evidencias: `docs/evidencias/lab2/E4_20261229T135435Z.txt` y `docs/evidencias/lab2/E5_20261229T172921Z.txt`. Eso hace que probar `reservar` sin Docker sea difícil y que el conocimiento esté concentrado.

## Opciones consideradas
1. Capas clásicas sin inversión de dependencias: rápido, pero el servicio sigue importando PostgreSQL, SMTP y el reloj; no resuelve la testabilidad.
2. No refactorizar y probar solo de extremo a extremo: no toca código, pero las pruebas siguen necesitando Docker, son lentas y el bus factor permanece.
3. No hacer nada: mantiene el riesgo; el conocimiento sigue concentrado y probar sin Docker sigue siendo difícil.
4. Reescribir desde cero: pierde el comportamiento que ya funciona en producción y es arriesgado.
5. Puertos y adaptadores: interfaces para repositorio de citas, notificador y reloj, con adaptadores para PostgreSQL, SMTP y el reloj del sistema.

## Decisión
Se elige la opción 5: refactorizar a puertos y adaptadores.

## Consecuencias
- Positivas: `reservar` se puede probar sin Docker, con dobles de repositorio, notificador y reloj, y el conocimiento deja de estar concentrado en una persona.
- Negativas (lo que aceptamos pagar): el coste del refactor, más interfaces e indirección, una curva de aprendizaje y un ritmo algo más lento a corto plazo.
- Cómo sabremos si nos equivocamos (indicador y umbral): si al terminar la Parte G los casos de uso de `reservar` no se pueden probar sin Docker, si la VG de `reservar` sigue por encima de 10 o si el ratio de deuda del código nuevo supera el 5 %.
