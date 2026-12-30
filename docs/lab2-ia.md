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

## Entrada 6

- **Herramienta:** Perplexity (asistente de IA conversacional), usado como tutor.
- **Prompt (literal, copiado tal cual):** "completa nis2_posicion como: provisionalmente dentro de alcance por [motivo]; se confirma con la Práctica 2, completa el motivo"; "rehaz el bash"; "comprueba el repositorio"; "no, pasa ADR: tiene 5 opciones, el estado está ligado a la fusión y los indicadores son medibles."; "dame la entrada de sed"; además de mis decisiones fix sobre cada comentario de la revisión y de pegar en el chat las salidas de mis comandos de terminal.
- **Código recibido (el fragmento, o la ruta del archivo donde está):** Scripts de bash con Python que sustituyen texto en docs/quality/PLAN-ACS.md y docs/adr/0001-arquitectura-hexagonal.md; el comando sed para cambiar «four options» por «five options» en la descripción del PR #11; y comandos gh pr comment.
- **Dónde lo usé (parte, archivo o pregunta):** Lab 2, Parte D, respuesta a la revisión del PR #11: RC-3, G1, RC-4, RC-6, G2, secciones 2, 3, 8 y 13 del plan, y la ADR-0001 (de cuatro a cinco opciones).
- **Propósito (para qué lo necesitaba):** Aplicar sin editar a mano los cambios que pedía el revisor y comprobar el estado del PR y del repositorio.
- **Qué hace (con mis palabras; línea a línea si es corto):** El asistente me dio los scripts que aplican los cambios y yo decidí qué hacer con cada comentario, ejecuté los scripts y hice los commits y los push. En la ADR, el revisor señaló que la opción 3 mezclaba «no hacer nada» y «reescribir desde cero»; las separé, de modo que la ADR pasó de cuatro a cinco opciones, la elegida pasó a ser la 5 (puertos y adaptadores) y la descripción del PR se actualizó con sed. También cambié el estado de la ADR para que pase a aceptada cuando el revisor apruebe y se fusione el PR, y sustituí «dos sprints» y «30 % de velocidad» por indicadores medibles. El asistente redactó el motivo de la posición sobre NIS2 a partir de fuentes web; el revisor pidió matizarlo y adopté su redacción. El asistente consultó el PR en modo lectura y no hizo commits ni cambios en GitHub.
- **Evidencia de ejecución:** commits a3327f0, 8e2f1fe y 4d52b6a del PR #11, descripción del PR con «five options» y comentarios publicados en el PR.

## Entrada 7

- **Herramienta:** Perplexity (asistente de IA conversacional), usado como tutor.
- **Prompt (literal, copiado tal cual):** "resume la parte E"; "comenzamos la parte E"; además de pegar en el chat las salidas de mis comandos de terminal y el código de servicio_citas.py y main.py para que me diera las pruebas.
- **Código recibido (el fragmento, o la ruta del archivo donde está):** tests/caracterizacion/test_reservar.py, tests/caracterizacion/test_horario.py y tests/caracterizacion/test_cancelar_historial.py.
- **Dónde lo usé (parte, archivo o pregunta):** Lab 2, Parte E, pasos E.2 a E.4 (caracterización de reservar, horario, cancelar e historial).
- **Propósito (para qué lo necesitaba):** Escribir las pruebas de caracterización a partir del código heredado sin perder tiempo con la sintaxis de pytest.
- **Qué hace (con mis palabras; línea a línea si es corto):** El asistente me dio los tres archivos a partir del código que le pegué. Yo los ejecuté (35 passed), los he leído y entiendo qué fija cada prueba: lo que el sistema hace hoy, incluidos tres comportamientos dudosos (solape de franjas, teléfono sin "+" y cita de cardiología a las 19:30 que acaba a las 20:15). Las citas a menos de 24 horas y las ya pasadas las inserto directamente en la base de datos porque la regla depende del reloj. Los commits y el PR los hice yo.
- **Evidencia de ejecución:** salida de pytest -m caracterizacion con 35 passed y el PR #14.

## Entrada 8

- **Herramienta:** Perplexity (asistente de IA conversacional), usado como tutor.
- **Prompt (literal, copiado tal cual):** "Arreglar rehashes"; además de pegar en el chat las salidas de mis comandos de terminal.
- **Código recibido (el fragmento, o la ruta del archivo donde está):** tests/caracterizacion/test_seguridad.py, el cambio de la consulta de historial() en src/citas_api/servicio_citas.py y los comandos bash para guardar y regenerar las evidencias E7a, E7b y E6.
- **Dónde lo usé (parte, archivo o pregunta):** Lab 2, Parte E, paso E.5 (corregir la inyección SQL con la prueba primero en rojo y después en verde).
- **Propósito (para qué lo necesitaba):** Corregir la vulnerabilidad detectada en C.5 sin perder el orden prueba en rojo, corrección y prueba en verde, y dejar las evidencias guardadas sin hacerlo a mano.
- **Qué hace (con mis palabras; línea a línea si es corto):** La prueba repite el ataque del Paso C.5 contra la API y exige que un teléfono con comillas no devuelva citas de otro paciente. La ejecuté antes de corregir y falló (E7a, código de salida 1): la API devolvía una cita ajena. Después cambié la consulta de historial() a un texto fijo con el parámetro :tel y el teléfono pasado aparte. La prueba pasó (E7b) y la suite completa dio 36 passed (E6). Tras fusionar el PR de caracterización rebasé la rama sobre main y regeneré E6 y E7b para que su cabecera apunte a commits que existen. Solo cambié esa consulta. El asistente redactó el cuerpo del PR #15 y el texto del borrador del aviso de seguridad privado, que revisé antes de enviarlos. Consultó el repositorio en modo lectura; los commits, el rebase y el push los hice yo.
- **Evidencia de ejecución:** docs/evidencias/lab2/E7a_20261229T210132Z.txt, docs/evidencias/lab2/E7b_20261229T213408Z.txt y docs/evidencias/lab2/E6_20261229T213409Z.txt; commits 963e06d (prueba en rojo) y a0955fc (corrección).

## Entrada 9

- **Herramienta:** Perplexity (asistente de IA conversacional), usado como tutor.
- **Prompt (literal, copiado tal cual):** "Ayudame con el problema del rebase"; además de pegar en el chat las salidas de mis comandos de terminal.
- **Código recibido (el fragmento, o la ruta del archivo donde está):** comandos bash para rebasar la rama sobre main, añadir mis respuestas a docs/lab2-bitacora.md y actualizar los hashes tras el rebase.
- **Dónde lo usé (parte, archivo o pregunta):** Lab 2, Parte E, pasos E.2 a E.5: respuestas de la bitácora (docs/lab2-bitacora.md) y resolución del problema del rebase de la rama.
- **Propósito (para qué lo necesitaba):** Dejar por escrito lo que hice en la Parte E (pruebas de caracterización, prueba en rojo y corrección) con los datos de mis evidencias, y resolver el problema del rebase de la rama sobre main.
- **Qué hace (con mis palabras; línea a línea si es corto):** Los comandos añaden mis respuestas al final de la bitácora y sustituyen los hashes que cambiaron al rebasar sobre main. Las respuestas parten de las salidas de mis comandos y de las evidencias E6, E7a y E7b; las revisé frase a frase. No cambia código ni pruebas, solo ese archivo de documentación. El asistente redactó el cuerpo del Issue #16 y del PR #17, que revisé antes de enviarlos.
- **Evidencia de ejecución:** no aplica a la redacción; los datos citados están en docs/evidencias/lab2/ (E6, E7a, E7b) y en los commits de la rama docs/bitacora-parte-e.

## Entrada 10

- **Herramienta:** DeepSeek (asistente de IA, chat), que generó la revisión de 20 puntos; y Perplexity (asistente de IA conversacional), usado como tutor para comprobar hechos, preparar datos y generar scripts bash.
- **Prompt (literal, copiado tal cual):** a DeepSeek: "Actúa como revisor senior de código Python…"; a Perplexity: "dame todo lo que necesito para completar el apartado enunciado datos etc en un archivo .md a partir de eso te pego la respuesta para analisis"; "con todo lo que te te pegado recompila la seccion f solo con lo correcto y dime lo que falta"; "prepara la tabla y todo lo entregable que sea correcto via cat"; "dame todo lo que tienes mio del apartado f en un solo fichero y lo que falta o esta mal. te lo devuelvo corregido y generas los cat para rellenar los ficheros"; "te lo dare en lenguaje natural para que tu lo adaptes ok?"; "dame todo lo necesario para contestar la entrada 10"; "hazlo en un bloque de texto y en primera persona"; "redacta todas las respuestas del apartado en tono honesto"; además de pegar en el chat las salidas de mis comandos de terminal.
- **Código recibido (el fragmento, o la ruta del archivo donde está):** la revisión de 20 puntos de DeepSeek sobre servicio_citas.py (guardada como E8, copia del texto que pegué en el chat de Perplexity), un archivo .md con el enunciado, el código numerado y los comandos de comprobación, y scripts bash que insertan mis textos en docs/revision-estructural.md.
- **Dónde lo usé (parte, archivo o pregunta):** Lab 2, Parte F, pasos F.1 a F.3 (docs/revision-estructural.md y evidencia E8).
- **Propósito (para qué lo necesitaba):** Obtener la revisión de una IA para auditarla, tener a mano los datos y los comandos de comprobación y pasar mis textos a los archivos sin editarlos a mano.
- **Qué hace (con mis palabras; línea a línea si es corto):** Perplexity redactó el cuerpo del PR de la Parte F, que revisé antes de enviarlo.
- **Evidencia de ejecución:** docs/evidencias/lab2/E8_20261229T232816Z.txt y docs/revision-estructural.md; PR #20 (https://github.com/ejmartinez0-lab/reservasalud/pull/20).

## Entrada 11

- **Herramienta:** Perplexity (asistente de IA conversacional), usado como tutor. Hoy también lo usé para generar código, scripts y borradores de texto.
- **Prompt (literal, copiado tal cual):** "como siempre dame preguntas, hechos necesarios etc para que te de las respuestas en mis palabras"; "dame el resto de datos en un solo bloque"; "#24 comprueba el repositorio"; "describe el aproval del reviewer"; "sugiere el comentario"; "comprueba el repoo"; "dime los comandos que necesito"; "genera la bitacora y laia"; además de pegar en el chat las salidas de mis comandos de terminal. Los literales de hoy, copiados con sus erratas del chat: "dame la review esperada del pr 27 y 25", "ayudame a redactar el comentario de los PR. daame pistas" y "dime que es lo que tengo que cambiar punto por punto o via script".
- **Código recibido (el fragmento, o la ruta del archivo donde está):** parte_g_borrador.zip (18 archivos): src/citas_api/dominio/{errores,modelos,reglas}.py, src/citas_api/aplicacion/{puertos,servicio}.py, src/citas_api/adaptadores/{postgres,reloj,smtp}.py, src/citas_api/api/app.py, src/citas_api/main.py, tests/unit/{dobles,test_reglas,test_servicio}.py y LEEME_PARTE_G.txt; además de los comandos de terminal para copiarlos, probarlos y subirlos. scripts/medirsuites.sh, tests/unit/test_api.py y los scripts temporales preparar_pr25.sh y subir_pr25.sh, que ejecuté desde /tmp.
- **Dónde lo usé (parte, archivo o pregunta):** Lab 2, Parte G (refactor a puertos y adaptadores), PR #24 y docs/lab2-bitacora.md. PR #27 y PR #25.
- **Propósito (para qué lo necesitaba):** Hacer el refactor de servicio_citas.py a dominio, aplicación y adaptadores sin perder el comportamiento que fijan las pruebas de caracterización, y tener a mano los datos para responder la bitácora con mis palabras. Medir la suite (E10a), ampliar las pruebas unitarias (26 tras el #27) y preparar el cuerpo y la subida del PR #25.
- **Qué hace (con mis palabras; línea a línea si es corto):** El asistente generó el borrador del código y me dio los comandos paso a paso. Yo los copié por pasos, ejecuté las pruebas (26 unitarias y 36 de caracterización: 62 passed; en el merge del PR #24 eran 22 y 58), hice los cuatro commits de código y el del borrado de servicio_citas.py, abrí el PR #24, pedí la revisión y lo fusioné. Cometí un error con git add -A, que añadió un clon anidado, y lo deshice con git reset --mixed HEAD~1. El asistente consultó el PR en modo lectura, sin hacer commits ni cambios en GitHub. También sugirió el texto del comentario de aprobación, y el revisor lo publicó tal cual; lo declaro aquí. Las respuestas de la bitácora parten de mis textos, con las correcciones que me señaló el asistente (el nombre del método avisar y el origen de la conexión al importar main.py). La IA generó hoy scripts/medirsuites.sh, tests/unit/test_api.py y borradores de la bitácora y de los cuerpos de los PR #27 y #25. Yo ejecuté medirsuites.sh para obtener E10a, integré test_api.py en el PR #27 e integré los borradores en la bitácora y en los cuerpos de los PR. Además, antes de recibir las reseñas, la IA redactó una lista de hallazgos esperados para los PR #27 y #25. La lista contenía, entre otros puntos: la plantilla y el Issue enlazado en el cuerpo del PR; la actualización de las cifras de la suite (22/58 en el merge del #24 frente a 26/62 tras el #27); la necesidad de una sección de medición del paso G.8 con los datos de E10a y su interpretación; la declaración en la Entrada 11 de medirsuites.sh, test_api.py y la ayuda con el texto de la bitácora; la distinción entre prompts literales y resúmenes; y la uniformidad de tono en G.5 y G.9. Esa lista coincidió casi punto por punto con las reseñas que recibieron ambos PR.
- **Evidencia de ejecución:** PR #24 (https://github.com/ejmartinez0-lab/reservasalud/pull/24), merge 4524f50, commits 06301ad, c298c12, 9931fb5, bfc021c y 24bb4e4, y la salida de pytest con 58 passed. E9, E10a, E10b, 4524f50, bf2bdd9 y los PR #27 y #25.

## Entrada 12

- **Herramienta:** Perplexity, usado como tutor y para generar configuración, scripts y borradores de texto.
- **Prompt (literal, copiado tal cual):** pegué el fichero «PARTE H - CUESTIONES Y HECHOS PARA RAZONAR» y pedí ayuda para responder las preguntas; literalmente: «responde a estas cuestiones» y «override al tema de la ia, redactalo como si fueraass yo, responde a las preguntas». Para la Parte I.4: pegué «PARTE I.4 - CUESTIONES Y HECHOS PARA RAZONAR» y «responde a estas cuestiones:». En ambos casos fui pegando también las salidas de mis comandos.
- **Código recibido (el fragmento, o la ruta del archivo donde está):** configuración TOML de import-linter en pyproject.toml (tres contratos), .pre-commit-config.yaml, workflow .github/workflows/calidad.yml, regla Semgrep .semgrep/reservasalud.yml, comandos de pip-compile, borradores de las ADR-0002 y ADR-0003, borradores de las respuestas de la bitácora de las Partes H e I.4, y los scripts de evidencias /tmp/parte_h1.sh, /tmp/parte_h2.sh, /tmp/parte_i23.sh, /tmp/parte_i4a.sh, /tmp/parte_i4b.sh.
- **Dónde lo usé (parte, archivo o pregunta):** Parte H (E11a, E11b) y Parte I.1–I.6 (E12a/b, E13a/b, E14a/b/c); PR #32 (import-linter), #34 (gates G0–G2, donde falló Trivy) y #39 (evidencias E12 y E14).
- **Propósito (para qué lo necesitaba):** convertir la promesa de la ADR-0001 (dominio aislado) en una prueba ejecutable con import-linter, montar los gates G0–G3 y demostrar con pruebas de fuego que cada gate falla cuando debe.
- **Qué hace (con mis palabras; línea a línea si es corto):** la IA generó la configuración de los tres contratos, los hooks de pre-commit, el workflow de calidad, la regla de Semgrep y los scripts de evidencia; consultó el repositorio en modo lectura y no hizo commits ni PR. Yo ejecuté los scripts, rompí la arquitectura a propósito en E11a (import smtplib y from sqlalchemy import text en dominio/modelos.py), vi la salida «Contracts: 1 kept, 2 broken», deshice el cambio con git restore, guardé E11b, añadí pydantic a la lista prohibida de aplicación tras comprobar con grep que nadie lo importa, y eliminé python-multipart tras comprobar con grep, pip show, pytest y lint-imports que no se usa. Las respuestas de la bitácora de las Partes H e I.4 las redactó la IA a partir de los enunciados y de las salidas de mis comandos que pegué; yo las revisé y las ejecuté contra el repositorio, pero el borrador de esos textos es de la IA. La ADR-0002 y la ADR-0003: la IA redactó el borrador, y el contenido y las decisiones son míos. Los commits y PR los hice yo.
- **Evidencia de ejecución:** E11a, E11b, E12a, E12b, E13a, E13b, E14a, E14b, E14c; PR #32, #34 y #39.

## Entrada 13

- **Herramienta:** Perplexity, usado como tutor y para generar el cambio de configuración y la prueba.
- **Prompt (literal, copiado tal cual):** «preparar el pr pequeño de la contraseña» (y las salidas de mis comandos que fui pegando).
- **Código recibido (el fragmento, o la ruta del archivo donde está):** cambio en src/citas_api/main.py (URL_BD = os.environ["DATABASE_URL"]), tests/unit/test_configuracion.py y el script /tmp/parte_i7.sh.
- **Dónde lo usé (parte, archivo o pregunta):** Parte I, incidente S6698; PR #41 (cierra el #40) y PR #45 (fila de riesgo en el plan).
- **Propósito (para qué lo necesitaba):** cerrar la vulnerabilidad BLOCKER de Sonar secrets:S6698 (contraseña de PostgreSQL como valor por defecto en main.py línea 15), que Gitleaks no detectó porque no tiene forma de token conocido.
- **Qué hace (con mis palabras; línea a línea si es corto):** la IA generó el cambio a variable de entorno obligatoria y la prueba nueva; consultó el repositorio en modo lectura y no hizo commits ni PR. Yo ejecuté la prueba en rojo antes del cambio y en verde después (63 pruebas en total), comprobé que Sonar pasa a 0 vulnerabilidades y subí el PR #41. La decisión de no rotar la contraseña (contenedor local con datos sintéticos) la tomé yo y quedó reflejada en el plan (PR #45).
- **Evidencia de ejecución:** salida roja y verde de pytest, PR #41, SonarQube Cloud con 0 vulnerabilidades.

## Entrada 14

- **Herramienta:** Perplexity, usado como tutor y para generar scripts y borradores de texto.
- **Prompt (literal, copiado tal cual):** «podemos seguir y dejar eso para despues?», «revisa el repo y continua por donde nos hemos quedado», «comprueba el repo», «vale, que quedaria de la practica en general?», «planteame como hiciste en otroas ocasiones un fichero con todo para que te de las respuestas de la bitacora, enunciados hechos, pistas etc», «genera la bitacora que falta en base a las respuestas que te he dado y la declaracion de ia».
- **Código recibido (el fragmento, o la ruta del archivo donde está):** /tmp/parte_j1.sh, comandos de PR, Release y E15, /tmp/riesgo_password.sh (el texto de la fila lo edité yo), los scripts /tmp/e13cd.sh, /tmp/bitacora_hi.sh y /tmp/cierre_docs.sh, y un documento de trabajo con enunciados, hechos y pistas para redactar las respuestas de la bitácora.
- **Dónde lo usé (parte, archivo o pregunta):** Parte J; PR #42 (plan v1.0.0, §12), #43 (E15 e índice) y #45 (fila de riesgo); Release v1.0.0; E15; evidencias E13c y E13d.
- **Propósito (para qué lo necesitaba):** cerrar el plan v1.0.0, la revisión final, la Release y la entrega.
- **Qué hace (con mis palabras; línea a línea si es corto):** la IA generó los scripts, los borradores y el documento de trabajo con enunciados y pistas para la bitácora; consultó el repositorio en modo lectura y no hizo commits ni PR. Yo ejecuté los scripts, actualicé las cifras del plan (§12), creé la Release v1.0.0 con --generate-notes, pasé el verificador (32 OK · 0 FALTA) y redacté con mis palabras las respuestas de J. El documento de trabajo lo usé como apoyo para esas respuestas de J; las respuestas de H e I.4 las redactó la IA (declarado en la Entrada 12). Tras fusionar el PR que contiene esta declaración, regenero el paquete evidencias-lab2-E007.tar.gz y su .sha256 con /tmp/paquete_final.sh para que incluyan E13c, E13d y el PR #49, los subo de nuevo con --clobber y repito E15; esa última E15 queda como evidencia.
- **Evidencia de ejecución:** PR #42, #43, #45 y #49; Release v1.0.0 (e19a139); E13c, E13d y E15.
