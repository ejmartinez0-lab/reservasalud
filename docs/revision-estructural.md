# Revisión estructural de `servicio_citas.py`

## Mi revisión (SOLID y code smells)

| Smell o principio | Dónde (línea) | Severidad | Comentario (Conventional Comments) |
|---|---|---|---|
| SRP reservar | 67–141 | alta | issue (blocking): reservar hace cinco cosas: valida (69–87), busca profesional (93–111), inserta (112–119), envía SMS (122–133) y monta la respuesta (135–141). Propongo extraer el envío de avisos a un método aparte y agrupar las validaciones en otra función. |
| DIP | 35, 80, 131, 153, 155, 172 | alta | issue (blocking): el servicio crea sus propias dependencias: create_engine en 35, smtplib.SMTP en 131 y 172, datetime.now() en 80, 153 y 155. Por eso no se puede probar sin Docker. Propongo recibirlas por constructor o como atributos asignables. |
| DRY SMS | 122–133 y 163–174 | media | suggestion (non-blocking): el bloque del SMS está duplicado en 122–133 y 163–174: mismo EmailMessage, remitente, dominio y SMTP. Propongo extraer _enviar_aviso(telefono, asunto, cuerpo). |
| OCP / dos fuentes de verdad | 15 y 88–91 | media | suggestion (non-blocking): la duración de cardiología está en DURACIONES (15) y también cableada en el if de 88–91. Propongo usar DURACIONES[esp] en lugar del if. |
| Manejo de errores SMTP | 132–133 y 173–174 | media | issue (blocking): s.send_message y s.quit() (132–133, 173–174) sin try/finally. Si el SMTP falla tras el commit, la cita queda confirmada, no se envía el aviso y la API devuelve 500. Propongo try/finally y capturar la excepción para no romper la respuesta. |

## Auditoría de la revisión de la IA

| Comentario de la IA (resumido) | Clasificación (correcto, discutible o alucinación) | Prueba que lo demuestra |
|---|---|---|
| #13 · SQL injection en historial(), línea 179 | discutible | ejecuté `awk 'NR>=176 && NR<=185'` y vi que la 179 es filas = conn.execute(; el WHERE está en la 182 (WHERE telefono = :tel) y el parámetro en la 184. La IA describe el estado anterior al PR #15 y su propia nota lo reconoce. |
| #14 · s.quit() innecesario si se usa with | correcto | ejecuté `python3 -c "import smtplib; print(hasattr(smtplib.SMTP,'__enter__'))"` y devolvió True. |
| #16 · historial no maneja la lista vacía de forma explícita | discutible | ejecuté `grep -n "lista_vacia" tests/caracterizacion/test_cancelar_historial.py` y el test ya existe; la IA pide algo ya hecho. |
| #6 · SMTP sin try/finally | correcto | ejecuté `sed -n '131,133p;172,174p'` y no hay try/except. La IA en su punto 6 sí menciona el 500 con la cita confirmada; lo que no desarrolla es el rollback. |
| #5 · Bloque del SMS duplicado | correcto | ejecuté `diff <(sed -n '122,133p') <(sed -n '163,174p')` y los bloques difieren solo en asunto y cuerpo del mensaje. |
| #15 · cita_id sin validar en cancelar | discutible | main.py:35 declara cancelar(cita_id: int); FastAPI valida el tipo por el path. Solo aplica si se invoca ServicioCitas.cancelar fuera de HTTP. |
| #10 · Falta de anotaciones de tipo y docstrings | correcto | ejecuté `grep -n " def "` y ninguno de los 5 def tiene anotación ni docstring. |
| #12 · datetime.now() sin zona horaria | discutible | ejecuté `grep -n "timezone\|tzinfo\|fromisoformat\|datetime.now"` y no hay timezone en el archivo (fromisoformat en 77, datetime.now() en 80, 153, 155). Funciona en hora local; añadir tz cambia el comportamiento. |
| #20 · Falta de pruebas, sin cubrir ramas de error | discutible | `grep -c "422\|409\|404"` da 8 en test_cancelar_historial.py y 4 en test_horario.py. test_reservar.py tiene 4. Las pruebas cubren errores (cancelar dos veces 409, inexistente 404, menos de 24 h 409, cita pasada 409). |
| #7 · N+1 en historial() | correcto | ejecuté `awk 'NR>=187 && NR<=191'` y el bucle hace una consulta por cita; JOIN con profesionales sobre profesional_id resuelve el nombre sin tocar otra lógica (el ORDER BY inicio se mantiene). |

## Comparación con la revisión de la IA

**1. Qué encontré yo que la IA no vio.** Dos cosas. Una: main.py línea 9 hace servicio = ServicioCitas() al importar, así que importar la API ya exige PostgreSQL antes de cualquier petición; la IA revisó servicio_citas.py aislado y ese efecto no aparece. Otra: el solapamiento del Issue #13, las 10:00 y las 10:15 de cardiología van a la misma doctora porque la consulta solo compara inicio = :i; la IA no lo menciona en ninguno de los 20 puntos.

**2. Qué vio la IA que yo no.** Números mágicos (punto 8), falta de anotaciones y docstrings (10), datetime.now() sin timezone (12), N+1 en historial() (7), LIMIT en profesionales (17), contraseña de PostgreSQL en el valor por defecto (11, línea 33), crear_tablas en el constructor (19), ausencia de unit tests con dobles (20) y quit() innecesario si se usa with (14).

**3. ¿Detectó la inyección SQL?** La menciona en el punto 13, pero con la línea mal: la 179 es filas = conn.execute(, el WHERE real está en 182 y el parámetro en 184. La propia nota de la IA reconoce que ya está parametrizada, así que describe el estado anterior al PR #15. La clasifico discutible, no alucinación: el diagnóstico del estado anterior es correcto, pero presentarlo como hallazgo del código actual es engañoso.

**4. Tiempo sin los tests de caracterización.** Con los 36 tests en verde y grep, cada afirmación son minutos: mirar una línea o ejecutar un test. Sin los tests, las de comportamiento (historial vacío, reservar con profesional libre, cancelar cancelada o pasada) requerirían escribir una prueba para cada una; y las que dependen de base de datos y de fechas relativas a datetime.now() costarían bastante más. Los tests convierten «creo que esto falla» en «esto falla y aquí está la evidencia».
