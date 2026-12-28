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

Compose me permite levantar de una vez los varios contenedores descritos en compose.yaml; si no, tendría que arrancarlos uno a uno con comandos largos. La guía señala que la API no debe arrancar hasta que PostgreSQL responda, y que eso se apoya en el healthcheck de PostgreSQL y el depends_on de la API. La Compose Specification incluye condition: service_healthy para esperar a que pase el healthcheck; con depends_on en forma corta no se espera a que la dependencia esté sana. Aún no he abierto el compose.yaml, así que no cito la línea exacta.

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

- Abrir `compose.yaml` en la Parte B y completar la línea exacta de `depends_on`.
- Guardar la evidencia E1 en el Paso A.7 con `scripts/evidencia.sh`.

## Sesión 2 (Partes D a F)

## Sesión 3 (Partes G y H)

## Sesión 4 (Partes I y J)
