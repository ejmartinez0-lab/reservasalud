# Bitácora del Lab 2 · ReservaSalud

Una entrada por sesión: qué hice, qué medí, qué me bloqueó y cómo lo resolví.
Las cifras que pide la guía se copian aquí; el anexo de evidencias las referencia.

## Sesión 1 (Partes 0 a C)


**Fecha:** 2026-12-28
**Entorno:** Ubuntu 24.04 en WSL2 (`esteban@NB-ESTEBAN`)

### Salidas de las comprobaciones

```text
$ python3 --version
Python 3.12.3

$ docker --version
Docker version 29.10.2, build 57d3ebd

$ docker compose version
Docker Compose version v5.8.1

$ make --version | head -1
GNU Make 4.3

$ docker ps -a --filter name=oralab-26ai
CONTAINER ID   IMAGE                                                COMMAND                  CREATED       STATUS                      PORTS                                         NAMES
d1d9aadc0fa5   container-registry.oracle.com/database/free:latest   "/bin/bash -c $SCRIP…"   6 weeks ago   Up 57 minutes (unhealthy)   0.0.0.0:1521->1521/tcp, [::]:1521->1521/tcp   oralab-26ai
```

Comprobaciones adicionales: Git 2.43.0, GitHub CLI 2.108.0 con sesión activa como `ejmartinez0-lab` (HTTPS), VS Code 1.151.1 y `docker run --rm hello-world` correcto.

Captura: `parte0-versiones.png`.

### ¿Qué versión de Docker Compose tengo y por qué la guía pide la 2.x o posterior?

Mi versión de Compose es v5.8.1. Lo comprobé con docker compose version, cuya salida fue Docker Compose version v5.8.1. Por eso uso docker compose, con espacio.

docker-compose era la v1, un programa de Python que se ejecutaba aparte; docker compose es la v2/v5, un plugin del CLI de Docker escrito en Go. La v1 leía el campo version del archivo, con valores de 2.0 a 3.8; la v2/v5 lo ignora y se basa en la Compose Specification. También cambian los nombres de contenedor: v1 usaba proyecto_servicio_1 y v2 usa proyecto-servicio-1.

Compose me permite levantar de una vez los varios contenedores descritos en compose.yaml; si no, tendría que arrancarlos uno a uno con comandos largos. La guía señala que la API no debe arrancar hasta que PostgreSQL responda, y que eso se apoya en el healthcheck de PostgreSQL y el depends_on de la API. La Compose Specification incluye condition: service_healthy para esperar a que pase el healthcheck; con depends_on en forma corta no se espera a que la dependencia esté sana. En mi compose.yaml, citas-api declara depends_on con postgres en condition: service_healthy (línea 35) y mailpit en service_started; el healthcheck de PostgreSQL, con pg_isready, empieza en la línea 13.

Si alguien usara una versión antigua, estaría usando una versión sin soporte desde junio de 2023 y fuera de lo que exige la guía, 2.x o posterior, para que el entorno coincida con CI y con el del profesor. La guía también fija las versiones de las imágenes de PostgreSQL y Mailpit en compose.yaml, no la versión de Compose, para que mi resultado y el del profesor coincidan, como medida de cadena de suministro del Lab 1.

### Notas de estudio

**Qué es un healthcheck.**
Es una comprobación periódica que Docker/Compose ejecuta dentro del contenedor para saber si el servicio está realmente listo, no solo si el contenedor está arrancado. Se define con un comando, por ejemplo pg_isready en PostgreSQL, y parámetros como intervalo, timeout, reintentos y periodo inicial. El contenedor pasa por estados como starting, healthy o unhealthy. Sirve para distinguir "el proceso existe" de "el servicio ya responde".

**Diferencia entre depends_on corto y largo.**
Forma corta: depends_on: [postgres]. Compose arranca primero PostgreSQL y después la API, pero solo espera a que el contenedor de PostgreSQL esté iniciado/creado; no espera a que su healthcheck pase ni a que acepte conexiones.
Forma larga: depends_on: postgres: condition: service_healthy. Compose espera a que el healthcheck de PostgreSQL esté en healthy antes de arrancar la API. También existe service_started y service_completed_successfully, pero para este caso lo relevante es service_healthy.

**Por qué importa el orden API–PostgreSQL.**
La API, al arrancar, suele conectarse a PostgreSQL para inicializar, migrar o atender peticiones. Si PostgreSQL todavía no acepta conexiones, la API puede fallar al conectar, entrar en reinicios o quedarse en un estado incorrecto. Por eso no basta con que el contenedor de PostgreSQL esté arrancado: hay que esperar a que responda. Eso es lo que consigue el healthcheck de PostgreSQL combinado con depends_on en forma larga y condition: service_healthy.

### Pendiente

- Hecho en la Parte B: la línea exacta de `depends_on` es la 35 de `compose.yaml`.
- Hecho en el Paso A.7: E1 guardada en `docs/evidencias/lab2/`.

## Sesión 2 (Partes D a F)

## Sesión 3 (Partes G y H)

## Sesión 4 (Partes I y J)

## Parte B · Ponerlo en marcha y entender el dominio

### A.7. ¿Qué diferencia hay, en la nota, entre copiar una función de una IA y declararlo bien, y dejar que un agente haga vuestros commits? ¿Por qué creéis que la política distingue así los dos casos?

En el primer caso el autor sigue siendo el estudiante. La IA es apoyo: tutoría, corrección o código copiado pero ejecutado, entendido y declarado. En una entrevista puede explicar el prompt, qué cambió, qué hace el código, cómo lo probó y qué decisiones tomó. La responsabilidad sigue siendo humana.

En el segundo, el agente decide qué se prepara y qué entra en cada commit. El commit existe sin revisión humana previa; si el estudiante revisara y decidiera antes del commit, ya no sería el caso de “la IA hace tus commits”.

El rastro también cambia. En la copia declarada queda docs/lab2-ia.md con el prompt, el código y la declaración, y los commits son del estudiante. Con un agente aparecen archivos como .claude, CLAUDE.md, AGENTS.md o .cursor, y/o commits con Co-authored-by de una IA. El verificador busca precisamente esas señales.

La penalización es distinta porque el primer caso es un uso declarado, supervisado y explicable; el segundo delega la creación del commit, deja una señal comprobable y elimina la revisión humana previa. Por eso se aplica el 35 % o 3 puntos, lo que sea mayor.

### B.2. Evidencia E3

Evidencia guardada: `docs/evidencias/lab2/E3_20261229T113512Z.txt`.

### B.3. Reglas de negocio de reservar y cancelar (código HTTP y mensaje)

En reservar, las comprobaciones van en este orden y la primera que falla responde:

1. Especialidad fuera de DURACIONES: 422, “Especialidad desconocida”.
2. Falta paciente o teléfono: 422, “Faltan datos del paciente”.
3. Teléfono no válido: 422, “Teléfono no válido”.
4. Fecha no parseable: 422, “Fecha no válida”.
5. Inicio anterior a ahora: 422, “No se puede reservar en el pasado”.
6. Fin de semana: 422, “La consulta no abre en fin de semana”.
7. Minuto no múltiplo de 15 o segundos distintos de cero: 422, “Las citas empiezan cada 15 minutos”.
8. Inicio antes de las 08:00 o después de las 19:30: 422, “Fuera del horario de consulta”.
9. Ningún profesional libre: 409, “No hay profesionales libres”.

En cancelar:

1. La cita no existe: 404, “La cita no existe”.
2. Estado distinto de activa: 409, “La cita ya estaba cancelada”.
3. Inicio anterior a ahora: 409, “La cita ya ha pasado”.
4. Menos de 24 horas de antelación: 409, “Solo se puede cancelar con 24 horas de antelación”.

El orden importa porque solo responde la primera comprobación que falla. Un sábado futuro a las 10:10 devuelve el error de fin de semana, no el de los 15 minutos, porque el fin de semana se comprueba antes. Si ese sábado ya hubiera pasado, antes saltaría la comprobación de pasado.

La regla de horario mira solo el inicio, no el fin. Por eso las 19:30 se aceptan: para cardiología terminan a las 20:15 y para el resto a las 20:00. Las 19:45 sí se rechazan.

Para decidir si hay profesional libre se recorren los profesionales de la especialidad y se cuenta si tienen una cita activa con el mismo inicio exacto. No se compara el intervalo completo. Por eso puede quedar solapada una cita de 08:00 a 08:45 con otra de 08:15 a 09:00 del mismo profesional: el código solo busca inicio igual a 08:15.

En cancelar se comprueba antes que la cita esté cancelada que si ha pasado. Una cita cancelada y pasada recibe “La cita ya estaba cancelada”.

Con los datos actuales no se pueden probar dos reglas de cancelar: “La cita ya ha pasado” y “Solo se puede cancelar con 24 horas de antelación”. Dependen de datetime.now() y de cuándo se ejecute la prueba; además, reservar impide crear citas pasadas por la API, así que la primera solo se alcanzaría insertando una cita pasada directamente o cambiando el reloj. La regla de reservar en el pasado sí se ejercitó con la fecha de 2020.

### B.4. ¿Cuántas flechas rojas os han salido? ¿Qué significa eso para probar reservar sin arrancar Docker?

En el recorrido de reservar salen tres flechas desde ServicioCitas hacia algo que no es Python puro: a PostgreSQL a través del engine y SQLAlchemy, al servidor SMTP a través de smtplib y al reloj del sistema a través de datetime.now().

Las sentencias SQL de reservar no son un número fijo: hay un SELECT de profesionales, un SELECT count dentro del bucle por profesional, cuyo número depende de cuántos haya y de cuándo se encuentre uno libre, y un INSERT final.

No se puede crear ServicioCitas sin PostgreSQL arrancado. create_engine es perezoso, pero init llama a crear_tablas(), que ejecuta CREATE TABLE y fuerza una conexión real.

Si el SMTP no responde, la cita ya está insertada y confirmada, porque el INSERT se confirma al salir del bloque de base de datos antes de enviar el correo. No se envía el aviso, la excepción sube sin capturar, la API devuelve 500 y no hay rollback de la cita. Con timeout de 10 segundos puede bloquearse hasta ese tiempo. En cancelar pasa lo mismo: el UPDATE se confirma antes del correo.

datetime.now() hace que una prueba pueda pasar un día y fallar otro porque compara con la hora real. Una reserva para hoy a las 08:00 pasa a las 07:00 y falla a las 09:00; el margen de 24 horas también cambia según el segundo de ejecución y el día de la semana.

Para probar reservar sin Docker habría que poder sustituir la base de datos, el cliente SMTP y el reloj. El código actual no los inyecta: crea el engine y las tablas en init, y llama directamente a smtplib.SMTP y datetime.now() dentro de los métodos.

![Mapa de componentes de reservar](evidencias/lab2/capturas/B4_mapa.png)

## Parte C · Diagnóstico: medir el punto de partida

### C.1. Medidas de Sonar (E4, main, commit c9e93df)

Evidencia: `docs/evidencias/lab2/E4_20261229T135435Z.txt`.

| Medida | Valor | Qué nos dice |
|---|---|---|
| Lines of Code | 431 | Tamaño moderado; por sí solo no indica calidad. |
| Maintainability rating | A (sqale_rating = 1.0) | Sonar estima buena mantenibilidad, pero no mide el riesgo del equipo ni el miedo a tocar el código. |
| Issues | Panel: 23; API: 25 (18 code smells y 7 vulnerabilidades) | Hay discrepancia UI/API sin resolver; el número de issues no debe leerse sin mirar severidad y tipo. |
| Technical Debt | 36 min | El esfuerzo de remediación estimado por Sonar es pequeño. |
| Technical Debt Ratio | 0,3 % | Deuda baja según la fórmula; no penaliza dependencias externas, reloj ni bus factor. |
| Security issues | 7 vulnerabilidades (API) | Incluye la inyección SQL Blocker de historial() y contraseña de PostgreSQL en claro; el riesgo de seguridad es alto aunque la mantenibilidad sea A. |
| Security Hotspots | 0 | No hay hotspots; las vulnerabilidades aparecen como issues de seguridad, no como hotspots. |
| Duplications | 0 % | No hay duplicación detectada. |

La lectura conjunta es que Sonar ve el código como mantenible y con poca deuda, pero eso no elimina los riesgos de seguridad ni los riesgos organizativos.

### C.2. Complejidad ciclomática: VG de cancelar, valor de Ruff para reservar y umbral para el código nuevo

VG de cancelar = 5. Lo calculo a mano: el método tiene cuatro if simples, sin bucles ni and/or dentro de las condiciones. Cada if cuenta como una decisión; los raise son ramas de esos if y el with no es una bifurcación. Por tanto, VG = 4 decisiones + 1 = 5.

Ruff para reservar = 13 (regla C901). Supera el umbral que propongo.

Umbral de VG para código nuevo: propondría VG ≤ 10, el límite clásico de McCabe, con aviso a partir de 8. reservar con 13 lo supera y habría que refactorizarlo, por ejemplo extrayendo las validaciones de entrada a funciones auxiliares. Para código heredado aceptaría hasta 13 solo si está cubierto por pruebas; para código nuevo, no.

Pruebas de cancelar sin controlar el reloj. Con VG = 5 hay cinco caminos: 404 (no existe), 409 cancelada, 409 pasada, 409 menos de 24 h y camino feliz. Las condiciones 3 y 4 comparan con datetime.now(), así que dependen del reloj real.

Mi respuesta principal es 4 pruebas estables si puedo insertar la cita pasada directamente en la base de datos: 404, cancelada, pasada con una fecha fija muy anterior (por ejemplo, 2020) y camino feliz con una fecha fija muy futura. La salvedad es que, si solo uso citas creadas por la API, son 3, porque reservar rechaza fechas pasadas y no puedo crear la cita pasada por esa vía. En ambos casos falta la de menos de 24 h: no se puede garantizar con una fecha fija porque necesita que el inicio caiga entre now y now + 24 h, y eso cambia según el día y la hora. Para tener las 5 deterministas haría falta controlar el reloj o construir el dato relativo a now.

Para el camino feliz con 2099, la fecha debe ser un día laborable y a una hora válida: múltiplo de 15 minutos entre 08:00 y 19:30, porque reservar la validaría antes de crearla.

### C.3. Hotspots y bus factor

Evidencia: `docs/evidencias/lab2/E5_20261229T172921Z.txt`.

| Archivo | Cambios (commits) | Suma de VG de sus funciones | Cambios × VG |
|---|---|---|---|
| src/citas_api/servicio_citas.py | 10 | 24 | 240 |
| src/citas_api/main.py | 3 | 5 | 15 |

El hotspot es servicio_citas.py: 10 cambios, suma de VG 24 y producto cambios × VG = 240. main.py queda en 3 cambios, suma VG 5 y producto 15. El hotspot está, por tanto, en servicio_citas.py, con 240 frente a 15: es donde se concentra el riesgo de complejidad y cambios.

En servicio_citas.py, Marta Ruiz hizo 8 de 10 cambios, el 80 %, y Óscar Lema 2, el 20 %. Eso es un bus factor alto: si Marta se va, se pierde gran parte del conocimiento sobre el archivo. La guía añade que la persona que lo entiende está a punto de irse, así que el riesgo no es teórico.

De los 15 mensajes, siguen Conventional Commits 4: chore:, feat(dominio):, docs: y fix:. Son 4/15 ≈ 26,7 %; el resto no sigue el formato.

### C.4. Ratio de deuda técnica

Sustitución: ratio = D / (c × L) = 36 / (30 × 431) = 36 / 12930 ≈ 0,00278 = 0,278 %, que redondeado coincide con el 0,3 % de E4.

La banda es A, porque está muy por debajo del 5 %. Pero esa A no refleja el miedo del equipo a tocar el código: el ratio no penaliza que la clase hable con PostgreSQL, SMTP y el reloj, ni que reservar tenga VG 13, ni que el 80 % de los cambios de servicio_citas.py sea de una sola persona. Por eso la calificación A debe leerse junto con C.2 y C.3: la deuda formal es baja, pero el riesgo real de mantenimiento y conocimiento es alto.

### C.5. Vulnerabilidad de historial()

La consulta se construye en historial() interpolando el teléfono directamente en un f-string dentro de text(...): se hace tel = telefono.replace(" ", "") y luego se concatena en WHERE telefono = '{tel}'. No se usan parámetros enlazados, así que el valor del path entra en el SQL.

Lo comprobé contra mi API local (puerto 18000, el publicado en mi compose.yaml): la primera orden devolvió 2 citas, las del teléfono 600111333, y la segunda, con x' OR '1'='1, devolvió 11 citas, incluidas las de otros pacientes y una cancelada. La condición queda como telefono = 'x' OR '1'='1', que es verdadera para todas las filas. Eso es un incidente de protección de datos porque expone datos de salud de terceros, categoría especial del RGPD, sin autorización; habría que valorarlo como posible brecha de confidencialidad y evaluar si procede notificación.

SonarQube la detectó en C.1 como Blocker, categoría Security, con CWE de inyección SQL.

La severidad que asigno es crítica: es una inyección SQL Blocker, accesible desde la API y con exposición de datos de salud. Según el plan de ReservaSalud, crítica son 48 h, así que disponemos de 48 h. No corrijo todavía la vulnerabilidad: se hará en la Parte E con una prueba en rojo primero. Tampoco abro un Issue público; va como borrador privado en GitHub Security Advisories, con título «Inyección SQL en el historial de pacientes», paquete citas-api, severidad justificada y sin el ataque detallado.

## Parte E · La red de seguridad: pruebas de caracterización

### E.2. La fila incómoda de la reserva

Cuando vi el resultado de la suite me chocó que las citas de las 10:00 y las 10:15 de cardiología fueran a la misma profesional, la Dra. Lucía Ferrer. Yo esperaría que la segunda fuera a otro cardiólogo, porque la primera dura 45 minutos y ocupa hasta las 10:45. Si a las 10:15 entra otra persona, hay dos citas que se solapan con la misma doctora.

Miré la consulta de disponibilidad y el motivo está ahí: busca inicio = :i, o sea, solo coincidencias de inicio exacto. Las 10:15 no coinciden con las 10:00, el solapamiento de 10:15 a 10:45 no se detecta y se asigna la misma profesional. El código no compara el rango completo, solo el inicio y nunca el fin.

El riesgo para el paciente es que dos citas que se solapan acaben con la misma doctora: una espera, o las consultas se pisan, y en una clínica eso no es aceptable.

No lo corrijo en este laboratorio por dos razones. La primera es el alcance: la Parte E es la inyección SQL de historial(), no cambiar la asignación de profesionales. Pasar la consulta a solapamiento real (inicio < :f AND fin > :i) cambia lo que hace el servicio y necesita prueba propia y revisar qué pasa con citas ya solapadas. La segunda es de método: la guía pide fijar primero lo que el código hace hoy, aunque sea raro, y mezclar caracterizar con corregir rompe ese orden. Queda registrado en el Issue #13 para no perderlo.

### E.3. Partición de equivalencia y valores límite

Los datos salen de test_horario.py, en la rama test/caracterizacion. Las tablas las rehago con mis palabras a partir de esos resultados.

**Clases de equivalencia**

| Tipo de caso | ¿Se acepta? | Valor de prueba | Respuesta observada |
|---|---|---|---|
| Antes de abrir | No | 07:45 | 422 «Fuera del horario de consulta» |
| Dentro del horario y múltiplo de 15 | Sí | 08:00, 08:15, 19:15 y 19:30 | 201 |
| Pasado el último inicio permitido | No | 19:45 | 422 «Fuera del horario de consulta» |
| Minuto que no cae en múltiplo de 15 | No | 10:10 | 422 «Las citas empiezan cada 15 minutos» |
| Sábado o domingo | No | sábado y domingo (weekday() 5 y 6) | 422 «La consulta no abre en fin de semana» |

**Valores límite**

| Frontera | Un paso antes | En la frontera | Un paso después |
|---|---|---|---|
| Apertura a las 08:00 | 07:45 → 422 | 08:00 → 201 | 08:15 → 201 |
| Último inicio a las 19:30 | 19:15 → 201 | 19:30 → 201 | 19:45 → 422 |

**Por qué esos valores.** Los elijo para que cada uno caiga claramente en su clase y fije el comportamiento sin ambigüedad. 07:45 es el último múltiplo de 15 antes de abrir, y por eso cae en «antes de abrir». 08:00 es el primer valor válido. 19:45 es el primer múltiplo de 15 después del último inicio permitido. Sábado y domingo son los dos valores que cumplen weekday() >= 5. El 10:10 no es el primer minuto no múltiplo de 15 dentro del horario (ese sería 10:01); es simplemente un valor cómodo, dentro del horario, para que el rechazo solo pueda venir de la regla de los 15 minutos y no del horario ni del fin de semana. Parto de que todos los valores de una clase se tratan igual; si el representante se comporta como espero, la clase queda fijada.

**Qué operador hace válido el 19:30.** La comparación es inicio.time() > time(19, 30), estrictamente mayor. Con > el 19:30 no entra en el rechazo; con >= sí. Por eso el 19:30 da 201 y el 19:45 da 422.

**¿Es razonable que una cita acabe a las 20:15?** No, en una clínica que cierra a las 20:00. El código solo comprueba el inicio y no compara el fin. Cardiología dura 45 minutos, así que las 19:30 terminan a las 20:15. El test lo marca como comportamiento actual; corregirlo supone comprobar que fin quepa en el horario, lo que cambia comportamiento y queda fuera de la Parte E.

**Orden de las comprobaciones.** El código mira primero pasado, después fin de semana, después los 15 minutos y por último el horario. Por eso el 07:50 da el error de los 15 minutos y no el del horario: la regla de los 15 minutos se evalúa antes.

### E.4. La regla de las 24 horas

La regla de cancelar compara fila.inicio - datetime.now() < timedelta(hours=24). Ese datetime.now() es la hora real de ejecución, así que el resultado de la prueba depende de cuándo se ejecute. Si creo una cita "mañana a las 08:00", a las 08:00 de hoy está a 24 h exactas y podría pasar; a las 09:00 ya son menos de 24 h y debe rechazarse. Y si la prueba corre un viernes, "mañana" es sábado y reservar la rechaza por fin de semana, así que ni siquiera se puede crear el escenario por la API. Por eso sería no determinista.

La forma de evitarlo es insertar la fila directamente en la base de datos con el inicio que necesito, saltándome las validaciones de reservar. En mi suite lo hice así: un INSERT con fecha relativa a datetime.now(), now + 2 horas para la de menos de 24 h y now - 2 horas para la pasada. Así el test crea el escenario que necesita sin depender de qué día es. Y también cubre la regla de «La cita ya ha pasado», que por la API tampoco se puede alcanzar, porque reservar rechaza fechas pasadas.

Me falta por probar el límite exacto de 24 horas. Aunque inserte inicio = now + timedelta(hours=24), entre el INSERT y la comparación de cancelar pasan milisegundos, y esos milisegundos hacen que la resta sea ligeramente menor que 24 h. Con el reloj real ese caso no se puede fijar de forma determinista. La guía lo resuelve en la Parte G con un reloj controlable que se pueda congelar.

### E.5. La inyección en rojo y en verde

Escribí la prueba antes de corregir para ver que falla con el código actual. Si la corrijo primero y luego escribo la prueba, no sé si la prueba detecta el fallo o simplemente pasa porque el código ya está bien. Escribirla antes, en rojo, prueba dos cosas a la vez: que el fallo existe y que la prueba es capaz de detectarlo. Después, la corrección la pone en verde. Es el orden que pide la guía: fijar primero lo que falla y luego corregirlo.

Cada evidencia demuestra algo concreto. E7a es la prueba en rojo: código de salida 1, y la API devuelve la cita de otro paciente cuando pido /pacientes/x' OR '1'='1/citas. Confirma que la inyección es real y que la prueba la detecta. El commit 963e06d es el que tiene la prueba en rojo. E7b es la prueba en verde: 1 passed después de la corrección, lo que confirma que el parche cierra la inyección. E6 es la suite completa en verde: 36 passed, 35 de caracterización y la de seguridad, lo que confirma que la corrección no rompe nada de lo que ya funcionaba. El commit de la corrección es a0955fc.

Solo cambié la consulta de historial() porque es la única que se construye concatenando el parámetro del path en un f-string (WHERE telefono = '{tel}'). El parche la pasa a texto fijo con el parámetro enlazado (WHERE telefono = :tel con {"tel": tel}). Las demás consultas ya usan parámetros enlazados, así que no hacía falta tocarlas. Es el cambio mínimo que cierra el fallo sin alterar nada más.

SonarQube la detectó en C.1 como Blocker, categoría Security, con CWE de inyección SQL.

Severidad. Asigno crítica, en la escala del plan (48 h). El CVSS 3.1 con el vector AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:N/A:N da 7,5, que es «alta» en la escala CVSS. La diferencia es que yo valoro además el impacto regulatorio: los datos de historial() son datos de salud, categoría especial del art. 9 RGPD, y su exposición es un incidente de protección de datos. Por eso defiendo crítica y 48 h. Si se prefiriera CVSS puro, sería alta (7 días). En el borrador del Security Advisory de GitHub pondré «High» (CVSS 7,5) y añadiré una nota de que la clasificación interna del plan es crítica por sensibilidad del dato.

Margen. E4 se guardó el 29-12 a las 13:54 UTC, así que con la escala crítica (48 h) el plazo vencía el 31-12 a las 13:54 UTC. El PR #15 se fusionó en main la noche del 29-12, unas 8 horas después de E4, dentro del plazo. El borrador del Security Advisory se cierra sin publicarlo, con la versión corregida indicada.

## F.4 Revisión de los PR de un compañero

Repositorio revisado: https://github.com/itmanager-trapiser/reservasalud (fork de este proyecto). Revisé su PR del plan (#1) y su PR de caracterización (#2) con Conventional Comments.

| PR | Etiqueta | Enlace |
|----|----------|--------|
| #1 Plan del laboratorio 2 | `question (non-blocking)` | https://github.com/itmanager-trapiser/reservasalud/pull/1#issuecomment-8204428838 |
| #2 Prueba de caracterización | `suggestion (non-blocking)` | https://github.com/itmanager-trapiser/reservasalud/pull/2#issuecomment-8204429456 |
| #2 Prueba de caracterización | `praise` | https://github.com/itmanager-trapiser/reservasalud/pull/2#issuecomment-8204430094 |

## Parte G · Refactor a puertos y adaptadores

**Fecha:** 2026-12-30
**PR:** #24, fusionado en `main` (merge `4524f50`). 5 commits, 18 archivos, +723 −244.

### G.1. Problema concreto de `servicio_citas.py` y cómo lo resuelve cada capa

`servicio_citas.py` mezclaba reglas de negocio, SQL, SMTP y reloj. Además, `reservar` tenía VG 13, el hotspot era 240 y el 80 % de los cambios estaban concentrados en una persona. Tenía tres dependencias externas sin sustituir: PostgreSQL, SMTP y el reloj.

El refactor separa responsabilidades:

- **Dominio:** errores, modelos y reglas puras. Código sin infraestructura, fácil de probar.
- **Aplicación:** define los puertos y el servicio de citas. Orquesta el caso de uso dependiendo de interfaces, no de PostgreSQL, SMTP ni reloj reales.
- **Adaptadores:** implementan esos puertos con PostgreSQL, SMTP y reloj reales.
- **API y main:** `api/app.py` expone las rutas y `main.py` actúa como raíz de composición: crea adaptadores, servicio y API.

La idea es que el servicio de citas deje de conocer detalles de infraestructura y que las reglas puras queden aisladas.

### G.2. Puerto y adaptador (ejemplo `Notificador` / `NotificadorSMTP`)

Un puerto es una interfaz o contrato que define lo que la aplicación necesita, sin decir cómo se implementa. Por ejemplo, `Notificador` con el método `avisar(telefono, asunto, texto)`.

Un adaptador es la implementación concreta de ese puerto para una tecnología real. Por ejemplo, `NotificadorSMTP` implementa `Notificador` enviando el aviso por SMTP.

El servicio depende de `Notificador`, no de `NotificadorSMTP`. En producción se inyecta `NotificadorSMTP`; en pruebas se inyecta un doble que no envía nada.

### G.3. Por qué ahora se prueba `reservar` sin Docker

Porque el servicio ya no construye directamente PostgreSQL, SMTP ni el reloj. Depende de puertos y se le inyectan dobles de prueba:

- `RelojFijo` sustituye al reloj real y hace determinista la hora.
- `RepositorioEnMemoria` sustituye a PostgreSQL y permite probar reglas y servicio sin base de datos.

Las 26 pruebas unitarias se ejecutan sin Docker: 6 en `test_reglas.py`, 16 en `test_servicio.py` y 4 en `test_api.py`; `dobles.py` aporta los dobles. Con el reloj controlable ya puedo fijar el límite exacto de las 24 horas que no pude probar en E.4: `test_cancelar_justo_a_24_horas_se_permite` y `test_cancelar_un_segundo_antes_de_las_24_horas_se_rechaza`.

Los adaptadores no tienen pruebas propias: solo comprobé que se importan («imports ok»). Las 36 pruebas de caracterización siguen usando TestClient en proceso.

### G.4. Cómo sé que el comportamiento no cambió

Las 36 pruebas de caracterización ya estaban en `main` y siguen en verde con el código nuevo. No hice una comparación antes y después ejecutando el código viejo, pero esas pruebas ya existían y pasan con el refactor, lo que sostiene que el comportamiento no cambió.

Al fusionar el PR #24 el total era 58 passed (22 unitarias y 36 de caracterización); tras el PR #27 son 62 passed (26 y 36). Tiempos: 6,50 s tras el commit de la API, 7,05 s tras borrar `servicio_citas.py` y 6,47 s sobre `main` tras el merge.

Las rutas se mantienen: `/salud`, `/especialidades`, `/citas`, `/citas/{cita_id}` y `/pacientes/{telefono}/citas`, además de `/docs`, `/redoc` y `/openapi.json`. Tras reconstruir el contenedor `citas-api`, `/salud` devuelve `{"estado":"ok"}` y `/especialidades` devuelve las tres especialidades.

`dominio/agenda.py` (`Franja`, `solapa`) ya estaba en `main` y este PR no lo toca. El solapamiento del Issue #13 queda documentado en `test_reservar_citas_solapadas_van_al_mismo_profesional_como_hoy`, así que se conserva el comportamiento actual.

### Medición de la suite (paso G.8 de la guía)

Nota: esta sección no es el G.8 de la bitácora («Riesgos que quedan»); se incluye con título propio porque la guía pide una medición del paso G.8.

Datos (E10a, media de 5 ejecuciones):

| Suite | Pruebas | Media de 5 ejecuciones | Por prueba |
|---|---|---|---|
| Caracterización | 36 | 5,37 s | 149,2 ms |
| Unitarias | 26 | 0,107 s | 4,1 ms |

Qué cumple RC-3 hoy. RC-3 exige cobertura de ramas de src/citasapi ≥ 60 % en G1 y ≥ 80 % del código nuevo en G2, con pytest-cov en GitHub Actions e informe en el run de G1. Hoy la suite unitaria corre sin Docker en 0,107 s (26 pruebas). pytest-cov está declarado en requirements-dev.txt (línea 3), por lo que la cobertura puede medirse en local; sin embargo, no hay evidencia de que la cobertura se mida y reporte en el run de G1: verificar_lab2.sh solo confirma que no hay calidad.yml. Por tanto, RC-3 no está cumplido todavía; lo que sí está medido en E10a es el coste de la suite sin cobertura.

Por qué las pruebas de 24 horas ya son deterministas. RC-5 exige 0 pruebas que dependan de datetime.now() sin reloj inyectado o congelado. Las pruebas de la regla de 24 h usan RelojFijo y los dos tests de frontera, test_cancelar_justo_a_24_horas_se_permite y test_cancelar_un_segundo_antes_de_las_24_horas_se_rechaza, de modo que no dependen del reloj real. Eso es lo que hace determinista esa regla; no el tiempo de ejecución de la suite.

Cálculo con N = 400 y 90 % unitarias. Con E10a: todas de caracterización serían 400 × 149,2 ms ≈ 59,7 s; con la pirámide, 0,9 × 400 × 4,1 + 0,1 × 400 × 149,2 = 1 476 + 5 968 ≈ 7,4 s. El cociente es 8,0, dentro del intervalo teórico (1 a 149,2 / 4,1 ≈ 36,4). Es una proyección con los datos de E10a, no una medida del gate de cobertura. No hay dato para afirmar que el gate no será cuello de botella: con pytest-cov activado la suite será más lenta.

Matiz: la suma de tiempos por prueba de las unitarias (0,107 s) es menor que el tiempo total de pytest (≈ 0,72 s), por arranque y recolección. El cálculo por prueba es una aproximación.

Cifras de la suite: 58 passed en el merge del #24 (4524f50; 22 unitarias + 36 de caracterización) y 62 passed tras el #27 (bf2bdd9; 26 unitarias + 36 de caracterización). La cifra vigente es 26/62.

Anotación para Issue aparte: PLAN-ACS.md usa src/citasapi en RC-3 y G1, pero el paquete real es src/citas_api; con esa ruta pytest-cov no mediría nada. También la columna v1.0.0 de «regla de 24 h determinista» pasará de No a Sí. Se corrige en PR aparte; enlace: https://github.com/ejmartinez0-lab/reservasalud/issues/28.

### G.5. Qué hice yo y qué hizo la IA

La IA (Perplexity):

- Generó `parte_g_borrador.zip` con 18 archivos: código, pruebas y `LEEME_PARTE_G.txt`.
- Me dio los comandos paso a paso.
- Consultó el PR en modo lectura en GitHub.
- Sugirió el texto del comentario de aprobación. Coincide palabra por palabra con la reseña publicada por el revisor, así que lo declaro.
- Generó hoy `scripts/medirsuites.sh`, `tests/unit/test_api.py` y borradores de la bitácora y de los cuerpos de los PR #27 y #25.
- Antes de recibir las reseñas, redactó una lista de hallazgos esperados para los PR #27 y #25. Esa lista coincidió casi punto por punto con las reseñas que recibieron ambos PR.

Yo:

- Copié los archivos y ejecuté las pruebas.
- Hice los commits y el push, y abrí y fusioné el PR.
- Pedí la revisión a `itmanager-trapiser`.
- Ejecuté los comandos y pegué las salidas.
- Ejecuté `medirsuites.sh` para obtener E10a, integré `test_api.py` en el PR #27 e integré los borradores en la bitácora y en los cuerpos de los PR.

La IA no hizo commits, push, apertura ni merge; eso lo hice yo.

### G.6. Qué salió mal con `git add -A` y cómo lo corregí

En el primer intento los `cp` fallaron porque `/tmp/g` estaba vacío y no se ejecutó ninguna prueba. Luego `git add -A` añadió un clon anidado `reservasalud/` y creó el commit `23637ce`.

Lo deshice con `git reset --mixed HEAD~1`. El clon estaba limpio: `docs/plan-lab2`, `0ac5779`, ya estaba en `origin/main`. Lo moví a `~/reservasalud_clon_duplicado`, sin borrarlo. Desde entonces uso `git add` solo con rutas concretas.

### G.7. Qué dejé sin arreglar a propósito y por qué

El Issue #13: el solapamiento de las 10:00 y las 10:15 de cardiología, que van a la misma doctora.

Lo conservo a propósito porque este PR es un refactor de estructura, no una corrección funcional. Cambiar esa regla habría mezclado refactor con cambio de negocio. Queda documentado en `test_reservar_citas_solapadas_van_al_mismo_profesional_como_hoy` y debe tratarse en un issue y un PR aparte.

### G.8. Riesgos que quedan

- **Sin CI:** todo se verificó a mano; el PR no tuvo check runs.
- **Conexión al importar `main.py`:** `RepositorioPostgres.__init__` llama a `crear_tablas()`, así que importar la app conecta con PostgreSQL. Funcionó porque el contenedor ya estaba en marcha. Este efecto ya existía en el `main.py` antiguo, según `revision-estructural.md`; el refactor lo conserva, pero lo traslada al adaptador. Sigue ocurriendo, no lo introduje yo.
- **Adaptadores sin pruebas propias:** solo se comprobó que se importan; PostgreSQL, SMTP y reloj reales no tienen integración automatizada.
- **Un único mantenedor:** riesgo de bus factor; el 80 % de cambios en una persona ya era un síntoma.
- **Revisión:** la reseña se publicó unos 3 minutos después de crear el PR, sin comentarios en líneas ni generales, y el PR no tuvo CI.
- **Fecha:** el PLAN-ACS fijaba la Parte G para el 2026-12-29 y el merge fue el 2026-12-30. Declaro un día de desviación.

Comprobado tras el merge: hice `git pull` en `main` (en `4524f50`, 58 passed), reconstruí el contenedor `citas-api` con el código nuevo y borré la rama local. La rama remota ya no existía en el servidor, porque GitHub la eliminó tras el merge.

### G.9. Qué mejoraría después

- Añadir CI con pytest para las pruebas unitarias y de caracterización.
- Probar los adaptadores con integración real o contenedores: PostgreSQL, Mailpit/SMTP y reloj.
- Quitar el efecto lateral de `main.py`: crear la conexión y los adaptadores con una fábrica o en el arranque de la app, no al importar.
- Corregir el Issue #13 en un PR separado, con regla explícita y pruebas nuevas.
- Reducir el bus factor: documentar composición, puertos y adaptadores, y repartir revisión y mantenimiento.

## Parte H · La arquitectura como prueba

### H.2. Prueba de fuego y dependencias transitivas

**¿Por qué se rompe también el contrato de los casos de uso si no he tocado aplicacion? ¿Qué me dice sobre las dependencias transitivas?**
Se rompe porque aplicacion.puertos importa dominio.modelos (línea 7) y dominio.modelos importa smtplib (línea 2) y sqlalchemy (línea 3). El contrato de casos de uso prohíbe smtplib, y aunque aplicacion no importa nada prohibido directamente, sí lo hace a través de dominio. Eso me dice que las dependencias transitivas cuentan: un import prohibido en una capa baja se propaga a las capas que la usan, aunque esas capas no lo hayan tocado.

**¿Qué vi en la salida de E11a que no habría visto leyendo el código?**
Vi la cadena transitiva completa y que el contrato de casos de uso se rompía sin haber tocado aplicacion. Leyendo el código no habría visto esa cadena a simple vista; la salida de lint-imports la muestra explícitamente, con los números de línea de cada salto.

## Parte I · Los gates G0 a G3

### I.4. Trivy frente a Dependabot

**¿Qué ventaja tiene Trivy en el pipeline frente a Dependabot, y qué ventaja tiene Dependabot frente a Trivy? ¿Qué pasa si mañana se publica una CVE nueva de una dependencia que hoy está limpia?**
Trivy corre en cada build del pipeline y bloquea el gate con un umbral de severidad; su ventaja es que detecta en el momento del PR y para el merge. Dependabot vigila las dependencias de forma continua y avisa cuando se publica una CVE nueva, aunque no haya un commit nuevo; su ventaja es que si mañana sale una CVE de una dependencia que hoy está limpia, Dependabot alerta sin esperar a que alguien ejecute el pipeline, mientras que Trivy solo la verá en la siguiente ejecución.

**¿Por qué es mejor eliminar la dependencia que actualizarla?**
Porque los hechos apuntan a una dependencia muerta: 8 alertas, todas en un solo paquete, y ningún uso en el código. Actualizar solo sirve para mantener vivo ese paquete y volver a parchearlo en la próxima CVE; eliminarlo resuelve el problema de raíz y reduce la superficie de ataque. La guía prefiere eliminar cuando no hay uso porque el coste de mantener es permanente y el beneficio es cero.

**¿Qué vi en el log de Trivy que no habría visto mirando solo requirements.in?**
El log de Trivy mostraba la versión instalada (0.0.17), las versiones corregidas de cada CVE (0.0.18, 0.0.22, 0.0.27, 0.0.30) y la severidad (HIGH), además de que el paquete entra por -r requirements.in. Mirando solo requirements.in se ve el pin y el comentario, pero no las CVE, ni la versión realmente instalada, ni que ningún otro paquete lo requiere.

## Parte H · La arquitectura como prueba

### H.2. Qué rompí en E11a y qué dos contratos fallaron

Añadí dos líneas a dominio/modelos.py: import smtplib (línea 2) y from sqlalchemy import text (línea 3). Fallaron dos contratos: el forbidden del dominio (por sqlalchemy) y el forbidden de casos de uso (por smtplib, que entra de forma transitiva). El contrato de capas siguió KEPT. La salida fue «Contracts: 1 kept, 2 broken», código 1.

### H.2. Por qué include_external_packages = true

Sin eso, import-linter solo mira imports entre paquetes del proyecto (citas_api.*) y no vería import sqlalchemy ni import fastapi. Los contratos forbidden son justamente contra frameworks e infraestructura externa, así que sin esa opción no servirían para lo que están.

### H.2. Dependencia transitiva

aplicacion.puertos importa dominio.modelos (línea 7) y dominio.modelos importa smtplib (línea 2) y sqlalchemy (línea 3). Aunque aplicacion no importa nada prohibido directamente, el contrato de casos de uso se rompe porque import-linter calcula el cierre transitivo y ve la cadena completa. Eso es lo que muestra E11a: la cadena con números de línea, no solo el import directo.

### H.2. Por qué añadí pydantic a la lista prohibida de aplicación

Comprobé con grep -rn "pydantic" src/citas_api/aplicacion src/citas_api/dominio y no lo importa nadie. La validación de entrada está en api/app.py con SolicitudCita, y los casos de uso usan las reglas puras del dominio. Así que pydantic quedó fuera de la lista de aplicación sin una razón técnica fuerte; lo añadí para endurecer el contrato, el coste es mínimo y si algún día hace falta se discute con una ADR de excepción. Es la segunda E11b, commit 9e7222e.

### H.3. Riesgo aceptado en la ADR-0002

Que alguien meta ignore_imports y silencie un contrato. Regla de equipo: cualquier ignore_imports exige ADR que justifique la excepción, y el revisor comprueba que no aparece en el diff sin ella. Indicador: ignore_imports en un diff sin ADR asociada; umbral > 0, se bloquea la revisión.

## Parte I · Los gates G0 a G3

### I.1. Hooks y SHA

Los hooks del último commit: trailing-whitespace, end-of-file-fixer, check-yaml, check-toml, check-merge-conflict, check-added-large-files, ruff-check, ruff-format, gitleaks e import-linter. Cada rev va fijado por SHA y no por etiqueta porque una etiqueta se puede reescribir (pasó con trivy-action en marzo de 2026), y un SHA no se mueve. Si la acción cambia, el SHA cambia y se ve en el diff.

### I.2. Sonar (hueco honesto)

El check «G2 · SonarQube Cloud (Sonar way)» salió en verde en #34, #42 y #45, y la cobertura en main está en 99,6 %. Pero la prueba de fuego que pide la guía —añadir una función nueva sin prueba en dominio/modelos.py en un PR de prueba y ver qué condición falla— no la hice. Lo digo como hueco, no como hecho. La idea que sí tengo clara: Sonar way aplica al código nuevo (Clean as You Code), así que el umbral de ≥80 % de cobertura y 0 issues nuevos se mide sobre lo que cambias, no sobre todo el pasado.

### I.3. Trivy frente a Dependabot

Trivy corre en cada build del pipeline y bloquea el PR en el momento del cambio (así falló E13a con python-multipart). Dependabot vigila de forma continua y propone el PR de arreglo aunque nadie toque el repo. Si mañana sale una CVE de una dependencia que hoy está limpia, Dependabot avisa sin esperar a una ejecución; Trivy solo la verá en la siguiente vez que se ejecute el pipeline.

### I.4. CVE de la 0.0.17 y por qué eliminé la dependencia

Según E13a, las cuatro HIGH eran: CVE-2024-53981 (corregida en 0.0.18, DoS por boundary mal formado), CVE-2026-24486 (0.0.22, escritura arbitraria de archivos), CVE-2026-42561 (0.0.27, DoS por demasiadas cabeceras de parte) y CVE-2026-53539 (0.0.30, DoS). Todas en python-multipart 0.0.17. El detalle del log de Trivy está guardado en E13c y las alertas de Dependabot en E13d. Dependabot mostraba 8 alertas del mismo paquete (4 altas, 1 media, 3 bajas); la versión que cierra todas es 0.0.31. La eliminé porque nadie la usaba: grep sin coincidencias en src/ y tests/, required-by vacío, entró en af6ec61 («wip justificantes») y salió en ed71fba; después, 26 passed + 36 deselected en unitarias, 36 passed + 26 deselected en caracterización, lint-imports 3 kept.

### I.5. Por qué el autor no aprueba su PR

Porque la aprobación es un control de segunda persona: si el autor pudiera aprobar, el gate no valida nada. Además reparte conocimiento y reduce el bus factor: el revisor (itmanager-trapiser) ha aprobado #39, #41, #42, #43 y #45.

### I.6. Qué vi fallar en cada gate

- **G0:** Gitleaks bloqueó un commit con un token falso ghp_ generado al momento (E12a); import-linter bloqueó from sqlalchemy import text en dominio/modelos.py (E12b).
- **G1:** el job de Semgrep falló con sql-construida-con-cadenas, 2 hallazgos bloqueantes, código 1, ejecución 52774713813, PR #36 cerrado sin fusionar (E14a); Trivy falló por las 4 HIGH de python-multipart, ejecución 52753252281, commit bf00c24 (E13a).
- **G3:** fusión rechazada por política, código 1 (E14b); BLOCKED / REVIEW_REQUIRED (E14c), PR #37 cerrado sin fusionar.

Y el incidente S6698: la contraseña por defecto de PostgreSQL en main.py línea 15 la vio Sonar, no Gitleaks, porque no tiene forma de token conocido. Eso enseña que cada gate cubre una cosa distinta; no se solapan tanto como parece. PR #41 lo cerró con os.environ["DATABASE_URL"] y tests/unit/test_configuracion.py (en rojo antes, en verde después), 63 pruebas y Sonar en 0 vulnerabilidades.

## Parte J · Revisión final, Release y entrega

**Cobertura 99,6 % e Issue #13.** Que la cobertura esté en 99,6 % y el Issue #13 siga abierto me dice que la cobertura mide líneas ejecutadas, no si las pruebas detectarían un cambio de comportamiento. La prueba de caracterización del solape de franjas está escrita para fijar el comportamiento actual, incluido el fallo: si alguien corrige la comparación, esa prueba se pondría roja, pero no porque haya detectado el defecto, sino porque fija el fallo a propósito. La cobertura no me dice si el resto de pruebas notaría un cambio así. Por eso en el Lab 3 quiero mutación: cambiar el código a propósito y ver qué pruebas se ponen rojas.

**Verificador y entrega.** Cuando el verificador dio 31 OK · 1 FALTA, lo que faltaba era el paquete de evidencias en la Release, `evidencias-lab2-E007.tar.gz` con su `.sha256`. Se adjuntó el paquete y el verificador pasó a 32 OK · 0 FALTA. Ahora hay que regenerarlo y volver a subirlo, porque se creó antes de E13c, E13d y del PR #49, así que el que está adjunto no incluye esas evidencias. El índice ya tiene una E15 con el paquete; lo que queda es regenerarlo y repetir E15 para que incorpore E13c, E13d y el PR #49.
