He leído la política de uso de IA de la asignatura.

# Declaración de uso de IA · Lab 2 · E007

## Entrada 1

- **Herramienta:** Perplexity (asistente de IA conversacional), usado únicamente como tutor.
- **Prompt (literal, copiado tal cual):** "comprueba el pr4"; "rellena las entradas por mi, ya que tu uso de de tutorizacion"; "tienes toda mi interaccion no viola ninguna regla que me automatices tu interaccion. dame el fichero en salida bash cat..."; además de pegar en el chat las salidas de mis comandos de terminal para que me dijera si eran correctas.
- **Código recibido (el fragmento, o la ruta del archivo donde está):** no aplica
- **Dónde lo usé (parte, archivo o pregunta):** Lab 2, Parte 0 (preparación del entorno) y Parte A (repositorio, plantilla de PR, ruleset de main, Dependabot, declaración de IA y evidencias).
- **Propósito (para qué lo necesitaba):** Que me indicara el orden de los pasos, en qué terminal o web ejecutar cada comando y si las salidas obtenidas eran las esperadas antes de avanzar.
- **Qué hace (con mis palabras; línea a línea si es corto):** El asistente me indica el siguiente comando o ajuste de GitHub y dónde ejecutarlo. Yo lo ejecuto y le pego la salida. Él la compara con lo que pide la guía y me confirma si puedo seguir. Consultó mi repositorio de GitHub en modo lectura (PR, issues) para comprobar su estado, pero no hizo ningún cambio. Todos los commits, merges y ajustes los hice yo.
- **Evidencia de ejecución:** no aplica

## Entrada 2

- **Herramienta:** Perplexity (asistente de IA conversacional), usado como tutor.
- **Prompt (literal, copiado tal cual):** "dame preguntas junto a hechos y datos que permitan responder por razonamiento. así te daré las respuestas"; "hazme un pack con todo para poder determinar que contestar"; "genera el texto para la bitacora (preguntas?)"; "dame comando bash para añadir al fichero estas respuestas"; además de pegar en el chat las salidas de mis comandos de terminal para que me dijera si eran correctas.
- **Código recibido (el fragmento, o la ruta del archivo donde está):** Comandos de terminal para make entorno, make arrancar, las reservas con curl, la evidencia E3 y el script ~/pack_b3_b4.sh (fuera del repositorio), que solo lee el código y hace peticiones a la API.
- **Dónde lo usé (parte, archivo o pregunta):** Lab 2, Parte B (B.1 a B.4), cambio del código provisional por E007 y la evidencia E3.
- **Propósito (para qué lo necesitaba):** Saber el orden de los pasos, dónde ejecutar cada comando, si las salidas eran las esperadas y qué datos del código y de las pruebas necesitaba para razonar mis respuestas de B.3 y B.4.
- **Qué hace (con mis palabras; línea a línea si es corto):** El asistente me da el siguiente comando y dónde ejecutarlo, yo lo ejecuto y le pego la salida, y él la compara con la guía. Me dio preguntas y datos para razonar, y le pedí dar formato Markdown a mis respuestas de la bitácora. Consultó mi repositorio de GitHub en modo lectura. No modificó servicio_citas.py ni hizo commits: los commits, merges y ajustes los hice yo.
- **Evidencia de ejecución:** docs/evidencias/lab2/E3_20261229T113512Z.txt

## Entrada 3

- **Herramienta:** asistente de IA (chat). Perplexity (asistente de IA conversacional), usado como tutor.
- **Prompt (literal, copiado tal cual):** "Corrige este diagrama Mermaid: etiquetas truncadas, saltos de línea con <br/>, añade navegador/curl y main.py, y marca en rojo solo las flechas que salen de ServicioCitas hacia PostgreSQL, SMTP y reloj."
- **Código recibido (el fragmento, o la ruta del archivo donde está):**  Imagen: docs/evidencias/lab2/capturas/B4_mapa.png
- **Dónde lo usé (parte, archivo o pregunta):** Lab 2, Parte B, paso B.4 (mapa de componentes).
- **Propósito (para qué lo necesitaba):** redacción y corrección del diagrama Mermaid del mapa de componentes B.4.
- **Qué hace (con mis palabras; línea a línea si es corto):** Cambios hechos por mí: revisé el conteo de flechas rojas, ajusté las etiquetas y comprobé que el diagrama coincide con el código de servicio_citas.py y main.py.
- **Evidencia de ejecución:** el propio diagrama

## Entrada 4

- **Herramienta:** Perplexity (asistente de IA conversacional), usado como tutor.
- **Prompt (literal, copiado tal cual):** "muéstrame todo lo necesario para responder la bitácora así lo analizo y te doy mis respuestas"; "como voy cambiando de pc, compruébalo todo, como voy falto de tiempo, sé escueto en las explicaciones agrupa los comandos y analiza mis resultados. acción reacción, vamos a darle ritmo, con cada bloque comprueba repositorio local y remoto. solo comandos bash. integra mis explicaciones en los documentos con cat no puedo perder el tiempo en abrir ficheros y editar manualmente"; "mete la respuesta en la bitácora"; además de pegar en el chat las salidas de mis comandos de terminal para que me dijera si eran correctas.
- **Código recibido (el fragmento, o la ruta del archivo donde está):** Comandos de terminal: ruff check con C901, git log y git shortlog, la evidencia E5 con scripts/evidencia.sh, la consulta a la API de SonarQube Cloud, la prueba de inyección SQL con curl contra mi API local y los comandos con cat para añadir mis respuestas a docs/lab2-bitacora.md.
- **Dónde lo usé (parte, archivo o pregunta):** Lab 2, Parte C (C.1 a C.5), docs/lab2-bitacora.md.
- **Propósito (para qué lo necesitaba):** Usé Perplexity como tutor en la Parte C para no perder tiempo con la herramienta: necesitaba los comandos de ruff, git y la API de Sonar, y ayuda para ordenar las medidas y el formato de la bitácora. La idea era que me diera datos y comandos para analizarlos yo, no que resolviera las preguntas.
- **Qué hace (con mis palabras; línea a línea si es corto):** El asistente me dio los comandos de ruff con C901, git log/git shortlog, la evidencia E5, la consulta a la API de SonarQube Cloud, la prueba de inyección con curl y los comandos de cat para la bitácora. También me pasó datos y formato Markdown. Los cálculos de VG, hotspot y ratio, y las respuestas de C.1 a C.5, los hice yo a partir de esos datos.
- **Evidencia de ejecución:** docs/evidencias/lab2/E4_20261229T135435Z.txt y docs/evidencias/lab2/E5_20261229T172921Z.txt

## Entrada 5

- **Herramienta:** Perplexity (asistente de IA conversacional), usado como tutor.
- **Prompt (literal, copiado tal cual):** "Voy punto por punto con las frases corregidas"; "dame los datos del pr, titulo plantilla etc"; "evalua la idoneidad: ..."; "como de publicarla, aprove, comment o request changes?"; además de pegar en el chat las salidas de mis comandos de terminal para que me dijera si eran correctas.
- **Código recibido (el fragmento, o la ruta del archivo donde está):** Comandos de terminal con cat para escribir docs/quality/PLAN-ACS.md y docs/adr/0001-arquitectura-hexagonal.md a partir de mis textos, el comando gh pr create del PR #11 y el comando gh pr edit con el cuerpo según la plantilla.
- **Dónde lo usé (parte, archivo o pregunta):** Lab 2, Parte D (D.1 a D.4), PR #11.
- **Propósito (para qué lo necesitaba):** Revisar mis requisitos RC-3 a RC-6, el plan y la ADR con datos de la Parte C, y pasar mis textos a los archivos sin editarlos a mano.
- **Qué hace (con mis palabras; línea a línea si es corto):** El asistente me señaló fallos (el orden de G4 a G6, el RACI sin A en cada fila, la ruta del historial del plan) y yo decidí cómo corregirlos con mis frases. Los comandos con cat solo copian mis textos a los archivos. No hizo commits ni cambios en GitHub: los hice yo.
- **Evidencia de ejecución:** PR #11 (https://github.com/ejmartinez0-lab/reservasalud/pull/11) y la salida de scripts/verificar_lab2.sh con OK en el plan v0.1 y en RC-n.
